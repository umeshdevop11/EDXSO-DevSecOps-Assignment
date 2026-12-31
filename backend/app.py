

import os
import uuid
import time
import logging

import redis
from flask import Flask, jsonify, request, g
from prometheus_client import (
    Counter,
    Gauge,
    Histogram,
    generate_latest,
    CONTENT_TYPE_LATEST,
)

from db import init_db, connect, ensure_user
from tasks import generate_video, celery
from observability import configure_json_logging


# Initialize database and structured logging
init_db()
configure_json_logging("api")

logger = logging.getLogger("api")

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ["APP_SECRET_KEY"]

redis_client = redis.Redis.from_url(
    os.environ["REDIS_URL"],
    socket_timeout=1
)


# Prometheus metrics
REQ = Counter(
    "http_requests_total",
    "HTTP requests",
    ["method", "route", "status"]
)

LAT = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration",
    ["route"]
)

QUEUE_LENGTH = Gauge(
    "edxso_queue_length",
    "Number of jobs waiting in the Celery queue"
)

FAILED_JOBS = Gauge(
    "edxso_jobs_failed_total",
    "Total number of failed jobs in the database"
)

FAILED_JOBS_5M = Gauge(
    "edxso_jobs_failed_last_5m",
    "Number of jobs that failed in the last five minutes"
)

WORKER_UP = Gauge(
    "edxso_worker_up",
    "Whether at least one Celery worker responds to ping"
)


@app.before_request
def before():
    g.started_at = time.time()

    incoming_id = request.headers.get("X-Request-ID", "").strip()

    if incoming_id and len(incoming_id) <= 100:
        g.request_id = incoming_id
    else:
        g.request_id = str(uuid.uuid4())


@app.after_request
def after(response):
    route = request.url_rule.rule if request.url_rule else "unmatched"

    REQ.labels(
        request.method,
        route,
        str(response.status_code)
    ).inc()

    LAT.labels(route).observe(
        time.time() - g.started_at
    )

    response.headers["X-Request-ID"] = g.request_id

    logger.info(
        "http_request",
        extra={
            "service": "api",
            "request_id": g.request_id,
            "method": request.method,
            "path": request.path,
            "status": response.status_code,
        }
    )

    return response


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/metrics")
def metrics():
    try:
        QUEUE_LENGTH.set(redis_client.llen("celery"))

        with connect() as conn:
            failed = conn.execute(
                "SELECT COUNT(*) AS total FROM jobs WHERE status='failed'"
            ).fetchone()

            recent = conn.execute(
                """
                SELECT COUNT(*) AS total
                FROM jobs
                WHERE status='failed'
                  AND updated_at >= NOW() - INTERVAL '5 minutes'
                """
            ).fetchone()

        FAILED_JOBS.set(failed["total"])
        FAILED_JOBS_5M.set(recent["total"])

    except Exception:
        logger.exception(
            "database_or_redis_metrics_collection_failed",
            extra={"service": "api"}
        )

    try:
        responses = celery.control.ping(timeout=1)
        WORKER_UP.set(1 if responses else 0)
    except Exception:
        WORKER_UP.set(0)

    return (
        generate_latest(),
        200,
        {"Content-Type": CONTENT_TYPE_LATEST}
    )


def user_id():
    # DEMO ONLY: replace with verified JWT/session identity in production.
    return request.headers.get("X-User-ID", "").strip()


@app.post("/api/generate")
def create_job():
    uid = user_id()

    if not uid or len(uid) > 100:
        return jsonify(error="X-User-ID required (demo identity)"), 401

    body = request.get_json(silent=True) or {}
    duration = body.get("duration_seconds", 30)

    if (
        not isinstance(duration, int)
        or isinstance(duration, bool)
        or not 30 <= duration <= 90
    ):
        return jsonify(error="duration_seconds must be 30..90"), 400

    ensure_user(uid)

    jid = str(uuid.uuid4())

    with connect() as conn:
        row = conn.execute(
            "SELECT credits FROM users WHERE user_id=%s FOR UPDATE",
            (uid,)
        ).fetchone()

        if row["credits"] < 1:
            return jsonify(error="insufficient credits"), 402

        conn.execute(
            "UPDATE users SET credits=credits-1 WHERE user_id=%s",
            (uid,)
        )

        conn.execute(
            """
            INSERT INTO jobs(job_id, user_id, status, duration_seconds)
            VALUES (%s, %s, 'queued', %s)
            """,
            (jid, uid, duration)
        )

    try:
        generate_video.delay(jid)

    except Exception:
        with connect() as conn:
            conn.execute(
                "UPDATE users SET credits=credits+1 WHERE user_id=%s",
                (uid,)
            )

            conn.execute(
                """
                UPDATE jobs
                SET status='failed', error='queue unavailable'
                WHERE job_id=%s
                """,
                (jid,)
            )

        return jsonify(error="queue unavailable"), 503

    logger.info(
        "generation_job_queued",
        extra={
            "service": "api",
            "request_id": g.request_id,
            "job_id": jid,
        }
    )

    return jsonify(job_id=jid, status="queued"), 202


@app.get("/api/jobs/<jid>")
def job_status(jid):
    uid = user_id()

    if not uid:
        return jsonify(error="X-User-ID required (demo identity)"), 401

    with connect() as conn:
        row = conn.execute(
            """
            SELECT job_id, status, duration_seconds, charged,
                   error, created_at, updated_at
            FROM jobs
            WHERE job_id=%s AND user_id=%s
            """,
            (jid, uid)
        ).fetchone()

    if not row:
        return jsonify(error="job not found"), 404

    row["created_at"] = row["created_at"].isoformat()
    row["updated_at"] = row["updated_at"].isoformat()

    return jsonify(row)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

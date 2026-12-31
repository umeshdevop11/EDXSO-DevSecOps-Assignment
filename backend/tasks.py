
import os
import time
import logging

from celery import Celery
from db import connect
from observability import configure_json_logging


configure_json_logging("worker")
logger = logging.getLogger("worker")

celery = Celery(
    "edxso",
    broker=os.environ["REDIS_URL"],
    backend=os.environ["REDIS_URL"]
)

celery.conf.update(
    task_acks_late=True,
    task_reject_on_worker_lost=True,
)


@celery.task(bind=True, max_retries=2, default_retry_delay=3)
def generate_video(self, job_id):

    logger.info(
        "job_received",
        extra={
            "service": "worker",
            "job_id": job_id,
        }
    )

    with connect() as conn:
        row = conn.execute(
            """
            SELECT status, duration_seconds
            FROM jobs
            WHERE job_id=%s
            FOR UPDATE
            """,
            (job_id,)
        ).fetchone()

        if not row or row["status"] in ("completed", "failed"):
            logger.info(
                "job_skipped",
                extra={"service": "worker", "job_id": job_id}
            )
            return

        conn.execute(
            """
            UPDATE jobs
            SET status='processing', updated_at=NOW()
            WHERE job_id=%s
            """,
            (job_id,)
        )

        duration = row["duration_seconds"]

    try:
        logger.info(
            "job_processing_started",
            extra={"service": "worker", "job_id": job_id}
        )

        # Simulated video generation
        time.sleep(duration)

        with connect() as conn:
            row = conn.execute(
                """
                SELECT status
                FROM jobs
                WHERE job_id=%s
                FOR UPDATE
                """,
                (job_id,)
            ).fetchone()

            if row and row["status"] != "completed":
                conn.execute(
                    """
                    UPDATE jobs
                    SET status='completed',
                        charged=TRUE,
                        updated_at=NOW()
                    WHERE job_id=%s
                    """,
                    (job_id,)
                )

        logger.info(
            "job_completed",
            extra={"service": "worker", "job_id": job_id}
        )

    except Exception as exc:

        logger.exception(
            "job_processing_failed",
            extra={"service": "worker", "job_id": job_id}
        )

        if self.request.retries < self.max_retries:
            raise self.retry(exc=exc)

        with connect() as conn:
            row = conn.execute(
                """
                SELECT user_id, status
                FROM jobs
                WHERE job_id=%s
                FOR UPDATE
                """,
                (job_id,)
            ).fetchone()

            if row and row["status"] != "completed":
                conn.execute(
                    """
                    UPDATE users
                    SET credits=credits+1
                    WHERE user_id=%s
                    """,
                    (row["user_id"],)
                )

                conn.execute(
                    """
                    UPDATE jobs
                    SET status='failed',
                        error=%s,
                        updated_at=NOW()
                    WHERE job_id=%s
                    """,
                    (str(exc)[:400], job_id)
                )

        logger.error(
            "job_marked_failed",
            extra={"service": "worker", "job_id": job_id}
        )

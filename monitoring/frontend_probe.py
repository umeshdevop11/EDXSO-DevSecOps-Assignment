
import os
import time
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.request import urlopen
from urllib.parse import urlparse

FRONTEND_API_BASE_URL = os.getenv(
    "FRONTEND_API_BASE_URL",
    "http://api:8000/api"
)

PROBE_HEALTH_URL = os.getenv(
    "PROBE_HEALTH_URL",
    "http://api:8000/health"
)

CHECK_INTERVAL = 10

metrics = {
    "frontend_api_probe_success": 0,
    "frontend_api_config_valid": 0,
    "frontend_api_health_reachable": 0,
}


def check_frontend_api():
    parsed = urlparse(FRONTEND_API_BASE_URL)

    # A browser frontend must not use localhost to reach a remote API.
    config_valid = (
        parsed.scheme in ("http", "https")
        and parsed.hostname not in ("localhost", "127.0.0.1", "::1")
    )

    health_reachable = 0

    try:
        with urlopen(PROBE_HEALTH_URL, timeout=3) as response:
            if response.status == 200:
                health_reachable = 1
    except Exception:
        health_reachable = 0

    metrics["frontend_api_config_valid"] = int(config_valid)
    metrics["frontend_api_health_reachable"] = health_reachable
    metrics["frontend_api_probe_success"] = int(
        config_valid and health_reachable
    )


def monitor():
    while True:
        check_frontend_api()
        time.sleep(CHECK_INTERVAL)


class MetricsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/metrics":
            self.send_response(404)
            self.end_headers()
            return

        body = (
            "# HELP frontend_api_probe_success Synthetic frontend API check\n"
            "# TYPE frontend_api_probe_success gauge\n"
            f"frontend_api_probe_success {metrics['frontend_api_probe_success']}\n"
            "# HELP frontend_api_config_valid Frontend API URL is valid\n"
            "# TYPE frontend_api_config_valid gauge\n"
            f"frontend_api_config_valid {metrics['frontend_api_config_valid']}\n"
            "# HELP frontend_api_health_reachable API health endpoint is reachable\n"
            "# TYPE frontend_api_health_reachable gauge\n"
            f"frontend_api_health_reachable {metrics['frontend_api_health_reachable']}\n"
        )

        encoded = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; version=0.0.4")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    threading.Thread(target=monitor, daemon=True).start()
    HTTPServer(("0.0.0.0", 9101), MetricsHandler).serve_forever()

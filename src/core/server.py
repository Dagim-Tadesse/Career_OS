"""Lightweight HTTP server for the Career OS prototype."""

from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from application_service import (
    authenticate_user,
    get_profile,
    list_applications,
    save_application,
    update_application_status,
)
from resume_generator import generate_tailored_resume


ROOT_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = ROOT_DIR / "src" / "frontend"
CONFIG_PATH = ROOT_DIR / "src" / "config" / "config.json"


def load_config() -> dict:
    """Load runtime configuration from config.json."""
    with open(CONFIG_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


class CareerOSHandler(SimpleHTTPRequestHandler):
    """Serve static frontend assets and JSON API endpoints."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)

    def _send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(raw.decode("utf-8"))

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/":
            self.send_response(HTTPStatus.FOUND)
            self.send_header("Location", "/login.html")
            self.end_headers()
            return

        if parsed.path == "/api/applications":
            params = parse_qs(parsed.query)
            user_id = params.get("user_id", [None])[0]
            apps = list_applications(user_id=user_id)
            self._send_json(HTTPStatus.OK, {"applications": apps})
            return

        super().do_GET()

    def do_POST(self) -> None:
        try:
            payload = self._read_json_body()
        except json.JSONDecodeError:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid JSON body"})
            return

        if self.path == "/api/login":
            user = authenticate_user(
                payload.get("email", ""), payload.get("password", "")
            )
            if not user:
                self._send_json(
                    HTTPStatus.UNAUTHORIZED, {"error": "Invalid email or password"}
                )
                return
            self._send_json(HTTPStatus.OK, {"user": user})
            return

        if self.path == "/api/generate-resume":
            user_id = payload.get("user_id", "")
            job_title = payload.get("job_title", "").strip()
            company = payload.get("company", "").strip()
            job_description = payload.get("job_description", "").strip()
            profile = get_profile(user_id)

            if not profile:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Profile not found"})
                return
            if not job_title or not company or not job_description:
                self._send_json(
                    HTTPStatus.BAD_REQUEST,
                    {"error": "Job title, company, and description are required"},
                )
                return

            result = generate_tailored_resume(
                profile, job_title, company, job_description
            )
            self._send_json(HTTPStatus.OK, result)
            return

        if self.path == "/api/applications":
            user_id = payload.get("user_id", "")
            job_title = payload.get("job_title", "").strip()
            company = payload.get("company", "").strip()
            matched_skills = payload.get("matched_skills", [])
            tailored_resume = payload.get("tailored_resume", "")
            status = payload.get("status", "Applied")

            if not user_id or not job_title or not company or not tailored_resume:
                self._send_json(
                    HTTPStatus.BAD_REQUEST,
                    {"error": "Missing required application fields"},
                )
                return

            try:
                record = save_application(
                    user_id, job_title, company, matched_skills, tailored_resume, status=status
                )
            except ValueError as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
                return
            self._send_json(HTTPStatus.CREATED, {"application": record})
            return

        if self.path == "/api/applications/status":
            app_id = payload.get("id", "")
            status = payload.get("status", "")
            try:
                updated = update_application_status(app_id, status)
            except ValueError as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
                return
            if not updated:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Application not found"})
                return
            self._send_json(HTTPStatus.OK, {"application": updated})
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})


def run() -> None:
    """Start the Career OS HTTP server."""
    cfg = load_config()
    host = cfg.get("host", "127.0.0.1")
    port = int(cfg.get("port", 8000))
    server = ThreadingHTTPServer((host, port), CareerOSHandler)
    print(f"Career OS server running at http://{host}:{port}/login.html")
    server.serve_forever()


if __name__ == "__main__":
    run()

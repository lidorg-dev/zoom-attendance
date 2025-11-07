# Zoom Attendance — minimal server

This is a minimal Python FastAPI service that fetches attendance reports from the Zoom REST API and exposes them via a small HTTP endpoint.

Quick start (assumes Python 3.11+):

1. Create a virtualenv and install deps:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Set environment variables (use Server-to-Server OAuth or OAuth token). Example using a pre-obtained bearer token:

```bash
export ZOOM_BEARER_TOKEN="<your_zoom_bearer_token>"
```

3. Run the server (development):

```bash
uvicorn src.app:app --reload --port 8000
```

4. Request an attendance report (example):

```bash
curl -X POST "http://localhost:8000/report" -H "Content-Type: application/json" -d '{"meeting_uuid": "<meeting_uuid>"}'
```

Notes
- This scaffold expects a bearer token (Zoom OAuth or Server-to-Server token) in `ZOOM_BEARER_TOKEN` environment variable. See README section "Auth" for options.
- Zoom provides multiple endpoints for meeting reports. This service uses the `GET /past_meetings/{meetingUUID}/participants` endpoint which requires the meeting UUID (not the numeric meeting ID).

Auth
- If you have a Server-to-Server OAuth app, use its access token as `ZOOM_BEARER_TOKEN`.
- If you use OAuth, obtain an access token with the correct scopes (reporting/meeting) and set it in `ZOOM_BEARER_TOKEN`.

Next steps
- Add scheduling (cron) or webhook support to call `/report` automatically for a range of meetings.
- Add CSV/XLSX exporter and email/Slack notifications.

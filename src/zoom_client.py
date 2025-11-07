"""Minimal Zoom API client used by the attendance service.

This client expects an environment-provided bearer token (ZOOM_BEARER_TOKEN).
It implements fetching past meeting participants using the `past_meetings` endpoint.
"""
from __future__ import annotations
import requests
from typing import Any, Dict, List, Optional

BASE = "https://api.zoom.us/v2"


class ZoomClient:
    def __init__(self, bearer_token: str) -> None:
        if not bearer_token:
            raise ValueError("bearer_token is required")
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Bearer {bearer_token}", "Content-Type": "application/json"})

    def get_past_meeting_participants(self, meeting_uuid: str, page_size: int = 300) -> List[Dict[str, Any]]:
        """Return a flattened list of participant dicts for a past meeting (meeting UUID required).

        This implements pagination using `next_page_token`.
        """
        if not meeting_uuid:
            raise ValueError("meeting_uuid is required")

        results: List[Dict[str, Any]] = []
        next_page_token: Optional[str] = ""

        while True:
            params = {"page_size": page_size}
            if next_page_token:
                params["next_page_token"] = next_page_token

            # meeting_uuid needs to be URL-encoded when passed in real requests; requests will handle it.
            url = f"{BASE}/past_meetings/{meeting_uuid}/participants"
            resp = self.session.get(url, params=params, timeout=30)
            resp.raise_for_status()
            payload = resp.json()

            # 'participants' is the expected field name
            items = payload.get("participants", [])
            results.extend(items)

            next_page_token = payload.get("next_page_token")
            if not next_page_token:
                break

        return results


def extract_attendance_fields(participant: Dict[str, Any]) -> Dict[str, Any]:
    """Pick a stable subset of fields from Zoom participant objects used in reports."""
    return {
        "id": participant.get("id"),
        "user_name": participant.get("user_name") or participant.get("name"),
        "email": participant.get("user_email") or participant.get("email"),
        "join_time": participant.get("join_time"),
        "leave_time": participant.get("leave_time"),
        "duration": participant.get("duration"),
    }

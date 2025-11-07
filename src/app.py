from __future__ import annotations
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import os

from .config import settings
from .zoom_client import ZoomClient, extract_attendance_fields

app = FastAPI(title="zoom-attendance")


class ReportRequest(BaseModel):
    meeting_uuid: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/report")
def report(req: ReportRequest):
    if not settings.zoom_bearer_token:
        raise HTTPException(status_code=500, detail="ZOOM_BEARER_TOKEN not configured")

    client = ZoomClient(settings.zoom_bearer_token)
    try:
        participants = client.get_past_meeting_participants(req.meeting_uuid)
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))

    simplified = [extract_attendance_fields(p) for p in participants]
    return {"meeting_uuid": req.meeting_uuid, "count": len(simplified), "participants": simplified}

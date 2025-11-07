from __future__ import annotations
import os
from typing import Optional

class Settings:
    zoom_bearer_token: Optional[str]
    port: int

    def __init__(self) -> None:
        self.zoom_bearer_token = os.environ.get("ZOOM_BEARER_TOKEN")
        self.port = int(os.environ.get("PORT", "8000"))

settings = Settings()

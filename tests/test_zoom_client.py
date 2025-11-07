from src.zoom_client import extract_attendance_fields


def test_extract_attendance_fields_basic():
    raw = {
        "id": "abc123",
        "user_name": "Alice",
        "user_email": "alice@example.com",
        "join_time": "2025-11-07T10:00:00Z",
        "leave_time": "2025-11-07T10:30:00Z",
        "duration": 1800,
    }

    out = extract_attendance_fields(raw)
    assert out["id"] == "abc123"
    assert out["user_name"] == "Alice"
    assert out["email"] == "alice@example.com"
    assert out["duration"] == 1800

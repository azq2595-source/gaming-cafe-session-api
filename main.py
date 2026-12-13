from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Gaming Cafe Session History API",
    description="API to retrieve gaming cafe player sessions",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Gaming Cafe Session API is running"}
sessions = [
    {
        "session_id": 1,
        "station_name": "PC-01",
        "start_time": "2026-12-14T09:00:00",
        "status": "active"
    },
    {
        "session_id": 2,
        "station_name": "PC-02",
        "start_time": "2026-12-14T10:00:00",
        "status": "completed"
    },
    {
        "session_id": 3,
        "station_name": "PS5-01",
        "start_time": "2026-12-14T11:00:00",
        "status": "expired"
    },
    {
        "session_id": 4,
        "station_name": "PC-01",
        "start_time": "2026-12-14T12:00:00",
        "status": "completed"
    },
    {
        "session_id": 5,
        "station_name": "PS5-02",
        "start_time": "2026-12-14T13:00:00",
        "status": "active"
    }
]
@app.get("/sessions")
def get_sessions(station_name: str = None, status: str = None):

    valid_statuses = ["active", "completed", "expired"]

    if status and status.lower() not in valid_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status. Allowed values are: active, completed, expired"
        )

    filtered_sessions = sessions

    if station_name:
        filtered_sessions = [
            session for session in filtered_sessions
            if session["station_name"].lower() == station_name.lower()
        ]

    if status:
        filtered_sessions = [
            session for session in filtered_sessions
            if session["status"] == status.lower()
        ]

    return {
        "total": len(filtered_sessions),
        "sessions": filtered_sessions
    }
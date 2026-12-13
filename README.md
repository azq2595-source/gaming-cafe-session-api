# Gaming Cafe Session History API

A simple REST API built using Python and FastAPI to retrieve gaming cafe player session history.

## Features

- Retrieve all gaming sessions.
- Filter sessions by station name.
- Filter sessions by status.
- Validate status values.
- Returns clear error messages for unsupported statuses.
- Uses in-memory sample data.

## Technologies Used

- Python
- FastAPI
- Uvicorn

## Project Structure

```text
gaming-cafe-session-api/
│
├── main.py
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd gaming-cafe-session-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m uvicorn main:app --reload
```

The API will be available at:

http://127.0.0.1:8000

## API Documentation

Interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoint

### GET /sessions

Returns gaming cafe sessions.

### Example Request 1: Get all sessions

```http
GET /sessions
```

### Example Request 2: Filter by status

```http
GET /sessions?status=active
```

You can also filter by station name:

```http
GET /sessions?station_name=PC-01
```

## Supported Status Values

- active
- completed
- expired

If an unsupported status is provided, the API returns HTTP 400 with a descriptive error message.

## Sample Response

```json
{
  "total": 2,
  "sessions": [
    {
      "session_id": 1,
      "station_name": "PC-01",
      "start_time": "2026-12-14T09:00:00",
      "status": "active"
    }
  ]
}
```

## Data Storage

The application uses an in-memory Python list containing sample gaming sessions. No external database is required.

---

Developed as part of the Software Engineering Internship Assignment for Hash For Gamers.
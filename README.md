# Gaming Cafe Session History API

A simple REST API built using Python and FastAPI to retrieve gaming cafe player session history.

## Features

- Retrieve all gaming sessions.
- Filter sessions by station name.
- Filter sessions by status.
- Validate status values.
- Return clear error messages for unsupported statuses.
- Uses in-memory sample data.

## Technologies Used

- Python
- FastAPI
- Uvicorn

## Project Structure

gaming-cafe-session-api/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore

## Setup Instructions

### 1. Clone the repository

git clone https://github.com/azq2595-source/gaming-cafe-session-api.git
cd gaming-cafe-session-api

### 2. Create a virtual environment

python -m venv venv

### 3. Activate the virtual environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

### 4. Install dependencies

pip install -r requirements.txt

### 5. Run the application

python -m uvicorn main:app --reload

The API will be available at:

http://127.0.0.1:8000

## API Documentation

Interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoint

### GET /sessions

Returns gaming cafe sessions.

### Query Parameters

| Parameter | Required | Description |
|---|---|---|
| station_name | No | Filters sessions by station name |
| status | No | Filters sessions by status |

Both parameters can be used together.

### Example Request 1: Get all sessions

GET /sessions

### Example Request 2: Filter by status

GET /sessions?status=active

You can also filter by station name:

GET /sessions?station_name=PC-01

## Supported Status Values

- active
- completed
- expired

If an unsupported status is provided, the API returns HTTP 400 Bad Request with a descriptive error message.

Example:

GET /sessions?status=invalid

Response:

{
  "detail": "Invalid status. Allowed values are: active, completed, expired"
}

## Sample Response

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

## Data Storage

The application uses an in-memory Python list containing sample gaming sessions. No external database is required.

---

Developed as part of the Software Engineering Internship Assignment for Hash For Gamers.
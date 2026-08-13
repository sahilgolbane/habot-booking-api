# Habot Booking API

A backend API for booking Learning Support Assistants (LSAs), built with FastAPI and PostgreSQL.

## Features
- Create parents, LSAs, and bookings
- Search LSAs by skill
- N+1 query optimization using SQLAlchemy joinedload
- Double-booking prevention (an LSA can't be booked twice while pending)
- Automated tests with Pytest

## Tech Stack
Python, FastAPI, SQLAlchemy, PostgreSQL, Pytest

## Setup
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
Visit `http://127.0.0.1:8000/docs`

## Endpoints
- `POST /api/v1/parents/` — create a parent
- `POST /api/v1/lsas/` — create an LSA
- `GET /api/v1/lsas/search/?skill=` — search LSAs by skill
- `POST /api/v1/bookings/` — create a booking (prevents double-booking)
- `GET /api/v1/bookings/` — list bookings with parent + LSA details (optimized)

## Running Tests
```bash
pytest test_main.py -v
```
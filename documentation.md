# Flask Outboard App — Project Documentation

## Overview

A scalable Flask backend for electric outboard testing, ESP8266 integration, and React frontend. Uses Supabase PostgreSQL for data storage. The API is modular, using Flask blueprints, and is fully documented with Swagger UI (Flasgger).

---

## Features

- ESP8266 data ingestion (voltage, current, speed, rpm, timestamp, etc.)
- Modular Flask blueprints for ESP, tester, GPS, environment, performance
- SQLAlchemy ORM with Supabase PostgreSQL
- REST API endpoints for data collection and retrieval
- CORS enabled for React frontend
- Environment-based configuration via `.env`
- Interactive API documentation at `/apidocs` (Swagger UI)

---

## Tech Stack

- Python 3.x
- Flask
- Flask-SQLAlchemy
- Flask-CORS
- Flasgger (Swagger UI)
- psycopg2-binary
- python-dotenv
- Supabase PostgreSQL

---

## Setup & Initialization

1. **Clone the repository and navigate to the project folder.**
2. **Create and activate a virtual environment:**
   ```
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```
3. **Install requirements:**
   ```
   pip install -r requirements.txt
   ```
4. **Configure your `.env` file** (see `.env.example` for format).
5. **Initialize the database:**
   - Run `db_init.py` to test the connection.
   - Use `db.create_all()` in a shell or on app start to create tables.
6. **Run the app:**
   ```
   python run.py
   ```
7. **Access Swagger UI:**
   - Open [http://localhost:5000/apidocs](http://localhost:5000/apidocs) in your browser.

---

## Environment Variables

Your `.env` file should include:

```
user=postgres.kxnconwkgedjnggushhh
password=YOUR_PASSWORD
host=aws-0-us-east-2.pooler.supabase.com
port=6543
dbname=postgres
```

Or use a `DATABASE_URL` for SQLAlchemy.

---

## Database Schema

See the PRD and `Tester App PRD.md` for full schema. Main tables:

- `trips`
- `esp_data`
- `test_meta`
- `environmental_data`
- `performance_metrics`
- `petrol_baselines`
- `load_conditions`
- `trip_gps_log`

---

## API Endpoints

All endpoints are prefixed with `/api`.

### Trip Management

- `POST /api/create-trip` — Create a new trip
- `GET /api/trips` — List all trips

### ESP8266 Data

- `POST /api/esp-data` — Store ESP8266 sensor data

### Tester Metadata

- `POST /api/test-meta` — Submit tester metadata

### Environmental Data

- `POST /api/environment` — Log environmental data

### GPS Log

- `POST /api/gps-log` — Log GPS data point

### Performance Metrics

- `POST /api/performance` — Submit performance metrics

### Merged Data

- `GET /api/latest-merged?trip_id=<TRIP_ID>` — Get merged latest data for a trip

---

## API Documentation

- All endpoints are documented with Swagger UI (Flasgger).
- Visit `/apidocs` for interactive documentation and testing.
- Each endpoint includes request/response schemas and example payloads.

---

## Example Usage

1. **Create a trip** (`POST /api/create-trip`)
2. **Post ESP, tester, environment, GPS, and performance data** (use respective POST endpoints)
3. **Get merged data** (`GET /api/latest-merged?trip_id=...`)
4. **List all trips** (`GET /api/trips`)

---

## Testing

- Use the provided Postman collection (`zazen-tester-app.postman_collection.json`) for quick API testing.
- Swagger UI also allows you to try endpoints interactively.

---

## Extending

- Add authentication (JWT, OAuth) as needed.
- Expand models and endpoints for new data types.
- Add more GET/PUT/DELETE endpoints for advanced queries and updates.

---

## Support

For questions or issues, see the code comments, Swagger UI, or contact the project maintainer.

---

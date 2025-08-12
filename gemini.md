# Project Requirements Document (PRD) — Flask Outboard App

## 1. Overview

A scalable Flask backend for electric outboard testing, ESP8266 integration, and React frontend. Uses Supabase PostgreSQL for data storage.

## 2. Key Features

- ESP8266 data ingestion (voltage, current, speed, rpm, timestamp)
- Modular Flask blueprints for ESP, tester, GPS, environment, performance
- SQLAlchemy ORM with Supabase PostgreSQL
- REST API endpoints for data collection and retrieval
- CORS enabled for React frontend
- Environment-based configuration

## 3. Database

- PostgreSQL (Supabase)
- Table: ESPData
  - id (int, PK)
  - trip_id (string)
  - voltage (float)
  - current (float)
  - speed (float)
  - rpm (float)
  - timestamp (datetime)

## 4. API Endpoints

- POST `/api/esp-data` — Store ESP8266 data
- (Extendable for tester, GPS, etc.)

## 5. Setup & Initialization

- `.env` file for DB credentials
- `db_init.py` for connection test
- `db.create_all()` for table creation

## 6. Tech Stack

- Python 3.x, Flask, Flask-SQLAlchemy, Flask-CORS, psycopg2-binary, python-dotenv
- Supabase PostgreSQL
- React (frontend, not covered here)

## 7. Next Steps

- Expand models and blueprints for tester, GPS, environment, performance
- Add authentication if needed
- Write unit tests
- Document API

---

pip install python-dotenv sqlalchemy psycopg2

from sqlalchemy import create_engine

# from sqlalchemy.pool import NullPool

from dotenv import load_dotenv
import os

# Load environment variables from .env

load_dotenv()

# Fetch variables

USER = os.getenv("user")
PASSWORD = os.getenv("password")
HOST = os.getenv("host")
PORT = os.getenv("port")
DBNAME = os.getenv("dbname")

# Construct the SQLAlchemy connection string

DATABASE_URL = f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DBNAME}?sslmode=require"

# Create the SQLAlchemy engine

engine = create_engine(DATABASE_URL)

# If using Transaction Pooler or Session Pooler, we want to ensure we disable SQLAlchemy client side pooling -

# https://docs.sqlalchemy.org/en/20/core/pooling.html#switching-pool-implementations

# engine = create_engine(DATABASE_URL, poolclass=NullPool)

# Test the connection

try:
with engine.connect() as connection:
print("Connection successful!")
except Exception as e:
print(f"Failed to connect: {e}")

```env
user=postgres
password=[YOUR-PASSWORD]
host=db.kxnconwkgedjnggushhh.supabase.co
port=5432
dbname=postgres
```

```env
user=postgres.kxnconwkgedjnggushhh
password=[YOUR-PASSWORD]
host=aws-0-us-east-2.pooler.supabase.com
port=6543
dbname=postgres
```

```env
user=postgres.kxnconwkgedjnggushhh
password=[YOUR-PASSWORD]
host=aws-0-us-east-2.pooler.supabase.com
port=5432
dbname=postgres
```

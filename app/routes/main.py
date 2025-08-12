from flask import Blueprint, jsonify, request
import psycopg2
from dotenv import load_dotenv
import os
from app import db
from app.models.models import Trip, ESPData, TestMeta, EnvironmentalData

main_bp = Blueprint("main", __name__)

# Load environment variables from .env
load_dotenv()


@main_bp.route("/")
def index():
    # Fetch individual variables from .env
    USER = os.getenv("user")
    PASSWORD = os.getenv("password")
    HOST = os.getenv("host")
    PORT = os.getenv("port")
    DBNAME = os.getenv("dbname")
    if not all([USER, PASSWORD, HOST, PORT, DBNAME]):
        return jsonify(
            {
                "status": "error",
                "message": "One or more database environment variables are not set.",
            }
        )
    try:
        connection = psycopg2.connect(
            user=USER, password=PASSWORD, host=HOST, port=PORT, dbname=DBNAME
        )
        cursor = connection.cursor()
        cursor.execute("SELECT NOW();")
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        return jsonify({"status": "success", "current_time": str(result[0])})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})


@main_bp.route("/trips", methods=["GET"])
def get_trips():
    """
    Get a list of all trips
    ---
    tags:
      - Trips
    responses:
      200:
        description: List of trips
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: string
              date:
                type: string
              tester_name:
                type: string
              engine_type:
                type: string
              engine_model:
                type: string
              notes:
                type: string
    """
    trips = Trip.query.all()
    return jsonify(
        [
            {
                "id": str(trip.id),
                "date": trip.date,
                "tester_name": trip.tester_name,
                "engine_type": trip.engine_type,
                "engine_model": trip.engine_model,
                "notes": trip.notes,
            }
            for trip in trips
        ]
    )


@main_bp.route("/create-trip", methods=["POST"])
def create_trip():
    """
    Create a new trip
    ---
    tags:
      - Trips
    parameters:
      - in: body
        name: body
        required: true
        schema:
          id: Trip
          required:
            - tester_name
            - date
            - engine_type
            - engine_model
          properties:
            tester_name:
              type: string
            date:
              type: string
              format: date-time
            engine_type:
              type: string
            engine_model:
              type: string
            notes:
              type: string
    responses:
      201:
        description: Trip created
    """
    data = request.get_json()
    trip = Trip(
        date=data.get("date"),
        tester_name=data.get("tester_name"),
        engine_type=data.get("engine_type"),
        engine_model=data.get("engine_model"),
        notes=data.get("notes"),
    )
    db.session.add(trip)
    db.session.commit()
    return jsonify({"message": "Trip created", "id": str(trip.id)}), 201


@main_bp.route("/latest-merged", methods=["GET"])
def latest_merged():
    """
    Get merged latest data from ESP, tester, and environment for a trip
    ---
    tags:
      - Merged Data
    parameters:
      - in: query
        name: trip_id
        type: string
        required: true
        description: Trip ID
    responses:
      200:
        description: Latest merged data
    """
    trip_id = request.args.get("trip_id")
    if not trip_id:
        return jsonify({"error": "trip_id is required"}), 400
    esp = (
        ESPData.query.filter_by(trip_id=trip_id)
        .order_by(ESPData.timestamp.desc())
        .first()
    )
    test_meta = (
        TestMeta.query.filter_by(trip_id=trip_id).order_by(TestMeta.id.desc()).first()
    )
    env = (
        EnvironmentalData.query.filter_by(trip_id=trip_id)
        .order_by(EnvironmentalData.id.desc())
        .first()
    )
    return jsonify(
        {
            "esp": (
                {k: str(getattr(esp, k)) for k in esp.__table__.columns.keys()}
                if esp
                else None
            ),
            "test_meta": (
                {
                    k: str(getattr(test_meta, k))
                    for k in test_meta.__table__.columns.keys()
                }
                if test_meta
                else None
            ),
            "environment": (
                {k: str(getattr(env, k)) for k in env.__table__.columns.keys()}
                if env
                else None
            ),
        }
    )

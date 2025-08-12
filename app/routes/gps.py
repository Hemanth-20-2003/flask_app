from flask import Blueprint, request, jsonify
from app import db
from app.models.models import TripGPSLog

gps_bp = Blueprint("gps", __name__, url_prefix="/api")


@gps_bp.route("/gps-log", methods=["POST"])
def post_gps_log():
    """
    Log GPS data point
    ---
    tags:
      - GPS Log
    parameters:
      - in: body
        name: body
        required: true
        schema:
          id: TripGPSLog
          required:
            - trip_id
            - timestamp
            - lat
            - lon
            - speed
          properties:
            trip_id:
              type: string
            timestamp:
              type: string
              format: date-time
            lat:
              type: number
            lon:
              type: number
            speed:
              type: number
    responses:
      201:
        description: GPS log saved
    """
    data = request.get_json()
    gps_entry = TripGPSLog(**data)
    db.session.add(gps_entry)
    db.session.commit()
    return jsonify({"message": "GPS log saved"}), 201


# Add GPS routes here

from flask import Blueprint, request, jsonify
from app import db
from app.models.models import (
    ESPData,
    TestMeta,
    EnvironmentalData,
    TripGPSLog,
    PerformanceMetrics,
)

esp_bp = Blueprint("esp", __name__, url_prefix="/api")


@esp_bp.route("/esp-data", methods=["POST"])
def post_esp_data():
    """
    Store ESP8266 sensor data
    ---
    tags:
      - ESP Data
    parameters:
      - in: body
        name: body
        required: true
        schema:
          id: ESPData
          required:
            - trip_id
            - timestamp
            - voltage
            - current
            - energy
            - speed
            - rpm
            - throttle
            - lat
            - lon
          properties:
            trip_id:
              type: string
            timestamp:
              type: string
              format: date-time
            voltage:
              type: number
            current:
              type: number
            energy:
              type: number
            speed:
              type: number
            rpm:
              type: number
            throttle:
              type: number
            lat:
              type: number
            lon:
              type: number
            motor_temp:
              type: number
    responses:
      201:
        description: ESP data saved
    """
    data = request.get_json()
    esp_entry = ESPData(**data)
    db.session.add(esp_entry)
    db.session.commit()
    return jsonify({"message": "ESP data saved"}), 201


tester_bp = Blueprint("tester", __name__, url_prefix="/api")


@tester_bp.route("/test-meta", methods=["POST"])
def post_test_meta():
    data = request.get_json()
    test_meta = TestMeta(**data)
    db.session.add(test_meta)
    db.session.commit()
    return jsonify({"message": "Test meta saved"}), 201


env_bp = Blueprint("environment", __name__, url_prefix="/api")


@env_bp.route("/environment", methods=["POST"])
def post_environment():
    data = request.get_json()
    env_entry = EnvironmentalData(**data)
    db.session.add(env_entry)
    db.session.commit()
    return jsonify({"message": "Environmental data saved"}), 201


gps_bp = Blueprint("gps", __name__, url_prefix="/api")


@gps_bp.route("/gps-log", methods=["POST"])
def post_gps_log():
    data = request.get_json()
    gps_entry = TripGPSLog(**data)
    db.session.add(gps_entry)
    db.session.commit()
    return jsonify({"message": "GPS log saved"}), 201


performance_bp = Blueprint("performance", __name__, url_prefix="/api")


@performance_bp.route("/performance", methods=["POST"])
def post_performance():
    data = request.get_json()
    perf_entry = PerformanceMetrics(**data)
    db.session.add(perf_entry)
    db.session.commit()
    return jsonify({"message": "Performance metrics saved"}), 201

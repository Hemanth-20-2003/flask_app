from flask import Blueprint, request, jsonify
from app import db
from app.models.models import PerformanceMetrics

performance_bp = Blueprint("performance", __name__, url_prefix="/api")


@performance_bp.route("/performance", methods=["POST"])
def post_performance():
    """
    Submit performance metrics for the trip
    ---
    tags:
      - Performance
    parameters:
      - in: body
        name: body
        required: true
        schema:
          id: PerformanceMetrics
          required:
            - trip_id
            - avg_speed
            - max_speed
            - total_energy_used
            - range_estimated
            - power_efficiency
            - cost_per_km
            - trip_duration
            - distance_traveled
          properties:
            trip_id:
              type: string
            avg_speed:
              type: number
            max_speed:
              type: number
            total_energy_used:
              type: number
            range_estimated:
              type: number
            power_efficiency:
              type: number
            cost_per_km:
              type: number
            trip_duration:
              type: string
            distance_traveled:
              type: number
    responses:
      201:
        description: Performance metrics saved
    """
    data = request.get_json()
    perf_entry = PerformanceMetrics(**data)
    db.session.add(perf_entry)
    db.session.commit()
    return jsonify({"message": "Performance metrics saved"}), 201

from flask import Blueprint, request, jsonify
from app import db
from app.models.models import EnvironmentalData

env_bp = Blueprint("environment", __name__, url_prefix="/api")


@env_bp.route("/environment", methods=["POST"])
def post_environment():
    """
    Log environmental data
    ---
    tags:
      - Environment
    parameters:
      - in: body
        name: body
        required: true
        schema:
          id: EnvironmentalData
          required:
            - trip_id
            - wind_speed
            - wind_direction
            - wave_height
            - water_temp
            - air_temp
            - barometric_press
            - current_strength
            - current_direction
          properties:
            trip_id:
              type: string
            wind_speed:
              type: number
            wind_direction:
              type: number
            wave_height:
              type: number
            water_temp:
              type: number
            air_temp:
              type: number
            barometric_press:
              type: number
            current_strength:
              type: number
            current_direction:
              type: number
    responses:
      201:
        description: Environmental data saved
    """
    data = request.get_json()
    env_entry = EnvironmentalData(**data)
    db.session.add(env_entry)
    db.session.commit()
    return jsonify({"message": "Environmental data saved"}), 201

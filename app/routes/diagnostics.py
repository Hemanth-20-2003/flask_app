from flask import Blueprint, request, jsonify
from app import db
from app.models.models import Diagnostics


diagnostics_bp = Blueprint("diagnostics", __name__, url_prefix="/api")


@diagnostics_bp.route("/diagnostics", methods=["POST"])
def post_diagnostics():
    """
    Create a diagnostics record
    ---
    tags:
      - Diagnostics
    parameters:
      - in: body
        name: body
        required: true
        schema:
          id: Diagnostics
          required:
            - timestamp
            - current
            - voltage
            - power
            - energy
            - motorTemp
            - ambientTemp
          properties:
            timestamp:
              type: string
              format: date-time
            current:
              type: number
            voltage:
              type: number
            power:
              type: number
            energy:
              type: number
            motorTemp:
              type: number
            ambientTemp:
              type: number
    responses:
      201:
        description: Diagnostics saved
    """
    data = request.get_json()
    entry = Diagnostics(**data)
    db.session.add(entry)
    db.session.commit()
    return jsonify({"message": "Diagnostics saved", "id": str(entry.id)}), 201


@diagnostics_bp.route("/diagnostics", methods=["GET"])
def get_diagnostics():
    """
    Retrieve diagnostics records
    ---
    tags:
      - Diagnostics
    parameters:
      - in: query
        name: limit
        type: integer
        required: false
        description: Limit number of results
        default: 100
    responses:
      200:
        description: Diagnostics retrieved successfully
    """
    limit = request.args.get('limit', 100, type=int)

    query = Diagnostics.query
    records = query.order_by(Diagnostics.timestamp.desc()).limit(limit).all()

    result = []
    for row in records:
        result.append({
            'id': str(row.id),\
            'timestamp': row.timestamp.isoformat() if row.timestamp else None,\
            'current': row.current,\
            'voltage': row.voltage,\
            'power': row.power,\
            'energy': row.energy,\
            'motorTemp': row.motorTemp,\
            'ambientTemp': row.ambientTemp
        })

    return jsonify(result), 200


@diagnostics_bp.route("/diagnostics/<uuid:diag_id>", methods=["GET"])
def get_diagnostics_by_id(diag_id):
    """
    Retrieve a diagnostics record by ID
    ---
    tags:
      - Diagnostics
    parameters:
      - in: path
        name: diag_id
        type: string
        required: true
        description: Diagnostics ID
    responses:
      200:
        description: Diagnostics retrieved successfully
      404:
        description: Diagnostics not found
    """
    row = Diagnostics.query.get(diag_id)
    if not row:
        return jsonify({"error": "Diagnostics not found"}), 404

    result = {
        'id': str(row.id),
        'timestamp': row.timestamp.isoformat() if row.timestamp else None,
        'current': row.current,
        'voltage': row.voltage,
        'power': row.power,
        'energy': row.energy,
        'motorTemp': row.motorTemp,
        'ambientTemp': row.ambientTemp
    }

    return jsonify(result), 200



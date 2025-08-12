from flask import Blueprint, request, jsonify
from app import db
from app.models.models import TestMeta

tester_bp = Blueprint("tester", __name__, url_prefix="/api")


@tester_bp.route("/test-meta", methods=["POST"])
def post_test_meta():
    """
    Submit tester metadata
    ---
    tags:
      - Test Meta
    parameters:
      - in: body
        name: body
        required: true
        schema:
          id: TestMeta
          required:
            - trip_id
            - boats_count
            - weight_total
            - distribution
            - equipment_info
          properties:
            trip_id:
              type: string
            boats_count:
              type: integer
            weight_total:
              type: number
            distribution:
              type: string
            equipment_info:
              type: string
    responses:
      201:
        description: Test meta saved
    """
    data = request.get_json()
    test_meta = TestMeta(**data)
    db.session.add(test_meta)
    db.session.commit()
    return jsonify({"message": "Test meta saved"}), 201


# Add tester routes here

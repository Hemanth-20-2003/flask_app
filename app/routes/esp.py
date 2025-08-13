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


@esp_bp.route("/esp-data", methods=["GET"])
def get_esp_data():
    """
    Retrieve ESP8266 sensor data
    ---
    tags:
      - ESP Data
    parameters:
      - in: query
        name: trip_id
        type: string
        required: false
        description: Filter by trip ID
      - in: query
        name: limit
        type: integer
        required: false
        description: Limit number of results
        default: 100
    responses:
      200:
        description: ESP data retrieved successfully
    """
    trip_id = request.args.get('trip_id')
    limit = request.args.get('limit', 100, type=int)
    
    query = ESPData.query
    
    if trip_id:
        query = query.filter(ESPData.trip_id == trip_id)
    
    esp_data = query.order_by(ESPData.timestamp.desc()).limit(limit).all()
    
    result = []
    for data in esp_data:
        result.append({
            'id': str(data.id),
            'trip_id': str(data.trip_id),
            'timestamp': data.timestamp.isoformat() if data.timestamp else None,
            'voltage': data.voltage,
            'current': data.current,
            'energy': data.energy,
            'speed': data.speed,
            'rpm': data.rpm,
            'throttle': data.throttle,
            'lat': data.lat,
            'lon': data.lon,
            'motor_temp': data.motor_temp
        })
    
    return jsonify(result), 200


@esp_bp.route("/esp-data/<uuid:data_id>", methods=["GET"])
def get_esp_data_by_id(data_id):
    """
    Retrieve specific ESP8266 sensor data by ID
    ---
    tags:
      - ESP Data
    parameters:
      - in: path
        name: data_id
        type: string
        required: true
        description: ESP data ID
    responses:
      200:
        description: ESP data retrieved successfully
      404:
        description: ESP data not found
    """
    esp_data = ESPData.query.get(data_id)
    
    if not esp_data:
        return jsonify({"error": "ESP data not found"}), 404
    
    result = {
        'id': str(esp_data.id),
        'trip_id': str(esp_data.trip_id),
        'timestamp': esp_data.timestamp.isoformat() if esp_data.timestamp else None,
        'voltage': esp_data.voltage,
        'current': esp_data.current,
        'energy': esp_data.energy,
        'speed': esp_data.speed,
        'rpm': esp_data.rpm,
        'throttle': esp_data.throttle,
        'lat': esp_data.lat,
        'lon': esp_data.lon,
        'motor_temp': esp_data.motor_temp
    }
    
    return jsonify(result), 200


tester_bp = Blueprint("tester", __name__, url_prefix="/api")


@tester_bp.route("/test-meta", methods=["POST"])
def post_test_meta():
    data = request.get_json()
    test_meta = TestMeta(**data)
    db.session.add(test_meta)
    db.session.commit()
    return jsonify({"message": "Test meta saved"}), 201


@tester_bp.route("/test-meta", methods=["GET"])
def get_test_meta():
    """
    Retrieve test metadata
    ---
    tags:
      - Test Meta
    parameters:
      - in: query
        name: trip_id
        type: string
        required: false
        description: Filter by trip ID
      - in: query
        name: limit
        type: integer
        required: false
        description: Limit number of results
        default: 100
    responses:
      200:
        description: Test meta retrieved successfully
    """
    trip_id = request.args.get('trip_id')
    limit = request.args.get('limit', 100, type=int)
    
    query = TestMeta.query
    
    if trip_id:
        query = query.filter(TestMeta.trip_id == trip_id)
    
    test_meta_list = query.order_by(TestMeta.id.desc()).limit(limit).all()
    
    result = []
    for meta in test_meta_list:
        result.append({
            'id': str(meta.id),
            'trip_id': str(meta.trip_id),
            'boats_count': meta.boats_count,
            'weight_total': meta.weight_total,
            'distribution': meta.distribution,
            'equipment_info': meta.equipment_info
        })
    
    return jsonify(result), 200


@tester_bp.route("/test-meta/<uuid:meta_id>", methods=["GET"])
def get_test_meta_by_id(meta_id):
    """
    Retrieve specific test metadata by ID
    ---
    tags:
      - Test Meta
    parameters:
      - in: path
        name: meta_id
        type: string
        required: true
        description: Test meta ID
    responses:
      200:
        description: Test meta retrieved successfully
      404:
        description: Test meta not found
    """
    test_meta = TestMeta.query.get(meta_id)
    
    if not test_meta:
        return jsonify({"error": "Test meta not found"}), 404
    
    result = {
        'id': str(test_meta.id),
        'trip_id': str(test_meta.trip_id),
        'boats_count': test_meta.boats_count,
        'weight_total': test_meta.weight_total,
        'distribution': test_meta.distribution,
        'equipment_info': test_meta.equipment_info
    }
    
    return jsonify(result), 200


env_bp = Blueprint("environment", __name__, url_prefix="/api")


@env_bp.route("/environment", methods=["POST"])
def post_environment():
    data = request.get_json()
    env_entry = EnvironmentalData(**data)
    db.session.add(env_entry)
    db.session.commit()
    return jsonify({"message": "Environmental data saved"}), 201


@env_bp.route("/environment", methods=["GET"])
def get_environment():
    """
    Retrieve environmental data
    ---
    tags:
      - Environment
    parameters:
      - in: query
        name: trip_id
        type: string
        required: false
        description: Filter by trip ID
      - in: query
        name: limit
        type: integer
        required: false
        description: Limit number of results
        default: 100
    responses:
      200:
        description: Environmental data retrieved successfully
    """
    trip_id = request.args.get('trip_id')
    limit = request.args.get('limit', 100, type=int)
    
    query = EnvironmentalData.query
    
    if trip_id:
        query = query.filter(EnvironmentalData.trip_id == trip_id)
    
    env_data_list = query.order_by(EnvironmentalData.id.desc()).limit(limit).all()
    
    result = []
    for env_data in env_data_list:
        result.append({
            'id': str(env_data.id),
            'trip_id': str(env_data.trip_id),
            'wind_speed': env_data.wind_speed,
            'wind_direction': env_data.wind_direction,
            'wave_height': env_data.wave_height,
            'water_temp': env_data.water_temp,
            'air_temp': env_data.air_temp,
            'barometric_press': env_data.barometric_press,
            'current_strength': env_data.current_strength,
            'current_direction': env_data.current_direction
        })
    
    return jsonify(result), 200


@env_bp.route("/environment/<uuid:env_id>", methods=["GET"])
def get_environment_by_id(env_id):
    """
    Retrieve specific environmental data by ID
    ---
    tags:
      - Environment
    parameters:
      - in: path
        name: env_id
        type: string
        required: true
        description: Environmental data ID
    responses:
      200:
        description: Environmental data retrieved successfully
      404:
        description: Environmental data not found
    """
    env_data = EnvironmentalData.query.get(env_id)
    
    if not env_data:
        return jsonify({"error": "Environmental data not found"}), 404
    
    result = {
        'id': str(env_data.id),
        'trip_id': str(env_data.trip_id),
        'wind_speed': env_data.wind_speed,
        'wind_direction': env_data.wind_direction,
        'wave_height': env_data.wave_height,
        'water_temp': env_data.water_temp,
        'air_temp': env_data.air_temp,
        'barometric_press': env_data.barometric_press,
        'current_strength': env_data.current_strength,
        'current_direction': env_data.current_direction
    }
    
    return jsonify(result), 200


gps_bp = Blueprint("gps", __name__, url_prefix="/api")


@gps_bp.route("/gps-log", methods=["POST"])
def post_gps_log():
    data = request.get_json()
    gps_entry = TripGPSLog(**data)
    db.session.add(gps_entry)
    db.session.commit()
    return jsonify({"message": "GPS log saved"}), 201


@gps_bp.route("/gps-log", methods=["GET"])
def get_gps_log():
    """
    Retrieve GPS log data
    ---
    tags:
      - GPS
    parameters:
      - in: query
        name: trip_id
        type: string
        required: false
        description: Filter by trip ID
      - in: query
        name: limit
        type: integer
        required: false
        description: Limit number of results
        default: 100
    responses:
      200:
        description: GPS log retrieved successfully
    """
    trip_id = request.args.get('trip_id')
    limit = request.args.get('limit', 100, type=int)
    
    query = TripGPSLog.query
    
    if trip_id:
        query = query.filter(TripGPSLog.trip_id == trip_id)
    
    gps_logs = query.order_by(TripGPSLog.timestamp.desc()).limit(limit).all()
    
    result = []
    for gps_log in gps_logs:
        result.append({
            'id': str(gps_log.id),
            'trip_id': str(gps_log.trip_id),
            'timestamp': gps_log.timestamp.isoformat() if gps_log.timestamp else None,
            'lat': gps_log.lat,
            'lon': gps_log.lon,
            'speed': gps_log.speed
        })
    
    return jsonify(result), 200


@gps_bp.route("/gps-log/<uuid:gps_id>", methods=["GET"])
def get_gps_log_by_id(gps_id):
    """
    Retrieve specific GPS log by ID
    ---
    tags:
      - GPS
    parameters:
      - in: path
        name: gps_id
        type: string
        required: true
        description: GPS log ID
    responses:
      200:
        description: GPS log retrieved successfully
      404:
        description: GPS log not found
    """
    gps_log = TripGPSLog.query.get(gps_id)
    
    if not gps_log:
        return jsonify({"error": "GPS log not found"}), 404
    
    result = {
        'id': str(gps_log.id),
        'trip_id': str(gps_log.trip_id),
        'timestamp': gps_log.timestamp.isoformat() if gps_log.timestamp else None,
        'lat': gps_log.lat,
        'lon': gps_log.lon,
        'speed': gps_log.speed
    }
    
    return jsonify(result), 200


performance_bp = Blueprint("performance", __name__, url_prefix="/api")


@performance_bp.route("/performance", methods=["POST"])
def post_performance():
    data = request.get_json()
    perf_entry = PerformanceMetrics(**data)
    db.session.add(perf_entry)
    db.session.commit()
    return jsonify({"message": "Performance metrics saved"}), 201


@performance_bp.route("/performance", methods=["GET"])
def get_performance():
    """
    Retrieve performance metrics
    ---
    tags:
      - Performance
    parameters:
      - in: query
        name: trip_id
        type: string
        required: false
        description: Filter by trip ID
      - in: query
        name: limit
        type: integer
        required: false
        description: Limit number of results
        default: 100
    responses:
      200:
        description: Performance metrics retrieved successfully
    """
    trip_id = request.args.get('trip_id')
    limit = request.args.get('limit', 100, type=int)
    
    query = PerformanceMetrics.query
    
    if trip_id:
        query = query.filter(PerformanceMetrics.trip_id == trip_id)
    
    perf_metrics = query.order_by(PerformanceMetrics.id.desc()).limit(limit).all()
    
    result = []
    for perf in perf_metrics:
        result.append({
            'id': str(perf.id),
            'trip_id': str(perf.trip_id),
            'avg_speed': perf.avg_speed,
            'max_speed': perf.max_speed,
            'total_energy_used': perf.total_energy_used,
            'range_estimated': perf.range_estimated,
            'power_efficiency': perf.power_efficiency,
            'cost_per_km': perf.cost_per_km,
            'trip_duration': str(perf.trip_duration) if perf.trip_duration else None,
            'distance_traveled': perf.distance_traveled
        })
    
    return jsonify(result), 200


@performance_bp.route("/performance/<uuid:perf_id>", methods=["GET"])
def get_performance_by_id(perf_id):
    """
    Retrieve specific performance metrics by ID
    ---
    tags:
      - Performance
    parameters:
      - in: path
        name: perf_id
        type: string
        required: true
        description: Performance metrics ID
    responses:
      200:
        description: Performance metrics retrieved successfully
      404:
        description: Performance metrics not found
    """
    perf_metrics = PerformanceMetrics.query.get(perf_id)
    
    if not perf_metrics:
        return jsonify({"error": "Performance metrics not found"}), 404
    
    result = {
        'id': str(perf_metrics.id),
        'trip_id': str(perf_metrics.trip_id),
        'avg_speed': perf_metrics.avg_speed,
        'max_speed': perf_metrics.max_speed,
        'total_energy_used': perf_metrics.total_energy_used,
        'range_estimated': perf_metrics.range_estimated,
        'power_efficiency': perf_metrics.power_efficiency,
        'cost_per_km': perf_metrics.cost_per_km,
        'trip_duration': str(perf_metrics.trip_duration) if perf_metrics.trip_duration else None,
        'distance_traveled': perf_metrics.distance_traveled
    }
    
    return jsonify(result), 200

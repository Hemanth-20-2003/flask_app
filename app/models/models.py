from app import db
from sqlalchemy.dialects.postgresql import UUID
import uuid


class Trip(db.Model):
    __tablename__ = "trips"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    date = db.Column(db.DateTime)
    tester_name = db.Column(db.String(100))
    engine_type = db.Column(db.String(50))
    engine_model = db.Column(db.String(100))
    notes = db.Column(db.Text)
    esp_data = db.relationship("ESPData", backref="trip", lazy=True)
    test_meta = db.relationship("TestMeta", backref="trip", lazy=True)
    environment = db.relationship("EnvironmentalData", backref="trip", lazy=True)
    performance = db.relationship("PerformanceMetrics", backref="trip", lazy=True)
    gps_logs = db.relationship("TripGPSLog", backref="trip", lazy=True)
    load_conditions = db.relationship("LoadCondition", backref="trip", lazy=True)


class ESPData(db.Model):
    __tablename__ = "esp_data"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trip_id = db.Column(UUID(as_uuid=True), db.ForeignKey("trips.id"))
    timestamp = db.Column(db.DateTime)
    voltage = db.Column(db.Float)
    current = db.Column(db.Float)
    energy = db.Column(db.Float)
    speed = db.Column(db.Float)
    rpm = db.Column(db.Float)
    throttle = db.Column(db.Float)
    lat = db.Column(db.Float)
    lon = db.Column(db.Float)
    motor_temp = db.Column(db.Float)


class TestMeta(db.Model):
    __tablename__ = "test_meta"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trip_id = db.Column(UUID(as_uuid=True), db.ForeignKey("trips.id"))
    boats_count = db.Column(db.Integer)
    weight_total = db.Column(db.Float)
    distribution = db.Column(db.Text)
    equipment_info = db.Column(db.Text)


class EnvironmentalData(db.Model):
    __tablename__ = "environmental_data"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trip_id = db.Column(UUID(as_uuid=True), db.ForeignKey("trips.id"))
    wind_speed = db.Column(db.Float)
    wind_direction = db.Column(db.Float)
    wave_height = db.Column(db.Float)
    water_temp = db.Column(db.Float)
    air_temp = db.Column(db.Float)
    barometric_press = db.Column(db.Float)
    current_strength = db.Column(db.Float)
    current_direction = db.Column(db.Float)


class PerformanceMetrics(db.Model):
    __tablename__ = "performance_metrics"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trip_id = db.Column(UUID(as_uuid=True), db.ForeignKey("trips.id"))
    avg_speed = db.Column(db.Float)
    max_speed = db.Column(db.Float)
    total_energy_used = db.Column(db.Float)
    range_estimated = db.Column(db.Float)
    power_efficiency = db.Column(db.Float)
    cost_per_km = db.Column(db.Float)
    trip_duration = db.Column(db.Interval)
    distance_traveled = db.Column(db.Float)


class PetrolBaseline(db.Model):
    __tablename__ = "petrol_baselines"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    engine_model = db.Column(db.String(100))
    load_profile = db.Column(db.String(100))
    avg_speed = db.Column(db.Float)
    fuel_consumption = db.Column(db.Float)
    efficiency = db.Column(db.Float)
    fuel_cost = db.Column(db.Float)


class LoadCondition(db.Model):
    __tablename__ = "load_conditions"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trip_id = db.Column(UUID(as_uuid=True), db.ForeignKey("trips.id"))
    passenger_count = db.Column(db.Integer)
    cargo_weight = db.Column(db.Float)
    seating_arr = db.Column(db.Text)


class TripGPSLog(db.Model):
    __tablename__ = "trip_gps_log"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trip_id = db.Column(UUID(as_uuid=True), db.ForeignKey("trips.id"))
    timestamp = db.Column(db.DateTime)
    lat = db.Column(db.Float)
    lon = db.Column(db.Float)
    speed = db.Column(db.Float)


class Diagnostics(db.Model):
    __tablename__ = "diagnostics"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    timestamp = db.Column(db.DateTime)
    current = db.Column(db.Float)
    voltage = db.Column(db.Float)
    power = db.Column(db.Float)
    energy = db.Column(db.Float)
    motorTemp = db.Column(db.Float)
    ambientTemp = db.Column(db.Float)

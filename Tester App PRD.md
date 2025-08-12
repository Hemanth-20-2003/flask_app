# Zazen System **Tester App**

![][image1]

# 🚀 Flask API Endpoints

| Endpoint | Method | Description | Request Body / Params |
| ----- | ----- | ----- | ----- |
| `/api/esp-data` | POST | ESP8266 posts live motor data (voltage, current, speed, etc.) | `trip_id`, `timestamp`, `voltage`, `current`, `energy`, `speed`, `rpm`, `throttle`, `lat`, `lon` |
| `/api/test-meta` | POST | Tester submits test metadata (boats count, weight, etc.) | `trip_id`, `boats_count`, `weight_total`, `distribution`, `equipment_info` |
| `/api/environment` | POST | Logs environmental data (wind, waves, temperature, etc.) | `trip_id`, `wind_speed`, `wave_height`, `air_temp`, etc. |
| `/api/gps-log` | POST | Logs GPS data points with timestamp and speed | `trip_id`, `timestamp`, `lat`, `lon`, `speed` |
| `/api/latest-merged` | GET | Returns merged latest data from ESP, tester, and environment | Query Param: `trip_id` |
| `/api/create-trip` | POST | Creates a new trip record with metadata (tester, engine info, etc.) | `tester_name`, `date`, `engine_type`, `engine_model`, `notes` |
| `/api/performance` | POST | Submits calculated performance metrics for the trip | `trip_id`, `avg_speed`, `max_speed`, `total_energy_used`, `range_estimated`, etc. |
| `/api/trips` | GET | Returns a list of all trips (basic info and IDs) | — |

# 📚Database Schema

# 🔧 Primary Database Tables 

| Table Name | Purpose |
| ----- | ----- |
| `trips` | Main identifier for a test/trip |
| `esp_data` | Continuous ESP sensor readings |
| `test_meta` | Tester inputs (boats, operator, etc.) |
| `environmental_data` | Weather & environmental conditions |
| `performance_metrics` | Summarized analytics for each trip |
| `petrol_baselines` | Baseline data for comparison |
| `load_conditions` | Load/passenger/cargo info |
| `trip_gps_log` | GPS path coordinates (if tracked) |

## **📄 1\. `trips` (Main test session log)**

| Column | Type | Description |
| ----- | ----- | ----- |
| id | UUID (PK) | Unique trip/test ID |
| date | TIMESTAMP | Trip start date & time |
| tester\_name | TEXT | Name of the operator/tester |
| engine\_type | TEXT | "Electric" or "Petrol" |
| engine\_model | TEXT | Engine ID/model |
| notes | TEXT | Optional field notes |

---

## **📊 2\. `esp_data` (Sensor readings from ESP8266)**

| Column | Type | Description |
| ----- | ----- | ----- |
| id | UUID (PK) |  |
| trip\_id | UUID (FK) | Links to `trips.id` |
| timestamp | TIMESTAMP | Time of the reading |
| voltage | FLOAT | Battery voltage (V) |
| current | FLOAT | Current (A) |
| energy | FLOAT | Energy used (Wh) |
| speed | FLOAT | Speed (km/h or knots) |
| rpm | FLOAT | Motor RPM |
| throttle | FLOAT | Throttle percentage |
| lat | FLOAT | GPS latitude |
| lon | FLOAT | GPS longitude |
| Motor Temp | FLOAT |  motor temperature |

**🧑‍🔧 3\. `test_meta` (Tester inputs)**

| Column | Type | Description |
| ----- | ----- | ----- |
| id | UUID |  |
| trip\_id | UUID (FK) | Links to `trips.id` |
| boats\_count | INTEGER | Number of boats in the test |
| weight\_total | FLOAT | Total test weight (kg) |
| distribution | TEXT | Notes on load distribution |
| equipment\_info | TEXT | Description of cargo/gear |

**🌊 4\. `environmental_data` (Per-trip)**

| Column | Type | Description |
| ----- | ----- | ----- |
| id | UUID |  |
| trip\_id | UUID (FK) | Links to `trips.id` |
| wind\_speed | FLOAT | Wind speed (km/h or knots) |
| wind\_direction | FLOAT | Degrees |
| wave\_height | FLOAT | Meters |
| water\_temp | FLOAT | Celsius |
| air\_temp | FLOAT | Celsius |
| barometric\_press | FLOAT | hPa |
| current\_strength | FLOAT | Water current in km/h |
| current\_direction | FLOAT | Direction in degrees |

---

## **🧮 5\. `performance_metrics` (Computed results)**

| Column | Type | Description |
| ----- | ----- | ----- |
| id | UUID |  |
| trip\_id | UUID (FK) | Links to `trips.id` |
| avg\_speed | FLOAT | Average speed |
| max\_speed | FLOAT | Max speed during trip |
| total\_energy\_used | FLOAT | Watt-hours |
| range\_estimated | FLOAT | Based on consumption |
| power\_efficiency | FLOAT | Wh per nautical mile |
| cost\_per\_km | FLOAT | Optional (if tariffs are known) |
| trip\_duration | INTERVAL | Time duration |
| distance\_traveled | FLOAT | km or nautical miles |

**🛠 6\. `petrol_baselines` (Reference data for comparison)**

| Column | Type | Description |
| ----- | ----- | ----- |
| engine\_model | TEXT | Petrol engine ID |
| load\_profile | TEXT | Description (e.g. “4 passengers”) |
| avg\_speed | FLOAT | km/h |
| fuel\_consumption | FLOAT | L/hr or L/km |
| efficiency | FLOAT | km per liter |
| fuel\_cost | FLOAT | per trip cost |

---

## **🧍‍♂️ 7\. `load_conditions` (Passenger/Cargo mapping)**

| Column | Type | Description |
| ----- | ----- | ----- |
| id | UUID |  |
| trip\_id | UUID (FK) | Links to `trips.id` |
| passenger\_count | INTEGER |  |
| cargo\_weight | FLOAT | kg |
| seating\_arr | TEXT | Description (e.g., “rear-heavy”) |

---

## **🗺️ 8\. `trip_gps_log` (Optional GPS path)**

| Column | Type | Description |
| ----- | ----- | ----- |
| id | UUID |  |
| trip\_id | UUID (FK) | Links to `trips.id` |
| timestamp | TIMESTAMP |  |
| lat | FLOAT | GPS latitude |
| lon | FLOAT | GPS longitude |
| speed | FLOAT | Calculated or reported speed |

![][image2]

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAC8AAAAGCAYAAABThMdSAAAAHklEQVR4XmOQW/Xx/1DFDOgCQwmPOn6g8KjjBwoDAOS8/s9EC0PsAAAAAElFTkSuQmCC>

[image2]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAC4AAAAGCAYAAAC8RqxsAAAAR0lEQVR4XrWNsQkAIADDvMT/8Tsv0MkOwSnQQJcOyZhrn9+GhJ6aj0ctJKEnPh61kISe+HjUQhJ64uNRC0noiY9HLSSh5+0CHh4lsGcxUScAAAAASUVORK5CYII=>
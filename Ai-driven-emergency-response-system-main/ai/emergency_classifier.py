from pathlib import Path
import joblib
from config.settings import MODEL_PATH

FEATURES = [
    "speed","acceleration","brake_pressure","steering_angle",
    "battery_temperature","battery_voltage","obstacle_distance"
]

def _rule_classify(d):
    if d.get("battery_temperature",0) >= 85: return "Battery Fire", 0.95
    if d.get("battery_temperature",0) >= 65: return "Battery Overheating", 0.90
    if d.get("brake_pressure",100) <= 8 and d.get("speed",0) >= 45: return "Brake Failure", 0.93
    if d.get("obstacle_distance",100) <= 3 and d.get("acceleration",0) <= -3: return "Collision", 0.94
    if d.get("obstacle_distance",100) <= 8: return "Obstacle Ahead", 0.90
    if d.get("road_condition") == "Flooded": return "Flood", 0.92
    if d.get("weather") == "Fog": return "Heavy Fog", 0.88
    if abs(d.get("steering_angle",0)) >= 30: return "Sensor Failure", 0.75
    return "Normal", 0.85

def classify_emergency(sensor_data):
    if Path(MODEL_PATH).exists():
        try:
            model = joblib.load(MODEL_PATH)
            X = [[float(sensor_data.get(f,0)) for f in FEATURES]]
            prediction = str(model.predict(X)[0])
            confidence = float(max(model.predict_proba(X)[0])) if hasattr(model,"predict_proba") else 0.80
            return {"emergency_type":prediction,"confidence":round(confidence,3),"method":"Random Forest"}
        except Exception:
            pass
    label, confidence = _rule_classify(sensor_data)
    return {"emergency_type":label,"confidence":confidence,"method":"Safety-rule fallback"}

from services.sensor_simulator import simulate_sensor_data
from ai.emergency_classifier import classify_emergency
from ai.severity_index import calculate_severity
from ai.decision_engine import recommend_response

def test_collision_pipeline():
    d=simulate_sensor_data("Collision")
    c=classify_emergency(d); s=calculate_severity(d,c["emergency_type"])
    r=recommend_response(c["emergency_type"],s["severity_level"],d)
    assert c["emergency_type"]!="Normal"
    assert 0<=s["severity_score"]<=100
    assert r["recommended_action"]

def test_normal_pipeline():
    assert "speed" in simulate_sensor_data("Normal")

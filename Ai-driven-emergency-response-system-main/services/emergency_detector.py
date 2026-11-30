from ai.emergency_classifier import classify_emergency

def detect_emergency(sensor_data):
    r=classify_emergency(sensor_data)
    return {"detected":r["emergency_type"]!="Normal",
            "emergency_type":r["emergency_type"],
            "confidence":r["confidence"],"method":r["method"]}

from utils.constants import RESPONSE_ACTIONS

def recommend_response(emergency_type, severity_level, data):
    if emergency_type == "Normal":
        action = RESPONSE_ACTIONS["Normal"]
    elif severity_level == "Critical":
        action = "Initiate immediate emergency response, issue high-priority V2V/V2I alerts, and move to the safest available state."
    elif severity_level == "High":
        action = "Reduce speed safely, activate emergency alerts, and recommend the nearest safe response route/stop."
    elif severity_level == "Medium":
        action = "Reduce speed, increase monitoring, warn nearby vehicles, and prepare a safe response."
    else:
        action = RESPONSE_ACTIONS.get(emergency_type, "Increase monitoring and proceed cautiously.")

    reasons=[]
    if data.get("speed",0)>60: reasons.append("high vehicle speed")
    if data.get("obstacle_distance",100)<8: reasons.append("short obstacle distance")
    if data.get("battery_temperature",25)>65: reasons.append("elevated battery temperature")
    if data.get("brake_pressure",100)<10 and data.get("speed",0)>40: reasons.append("low braking pressure")
    if not reasons: reasons.append("current sensor and environment conditions")
    return {"recommended_action":action,
            "explanation":"Decision influenced by "+", ".join(reasons)+"."}

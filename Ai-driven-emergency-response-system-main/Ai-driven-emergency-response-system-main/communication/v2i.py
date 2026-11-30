from datetime import datetime
from ai.trust_engine import calculate_trust

def create_v2i_alert(vehicle_id, emergency_type, severity, location):
    msg={"timestamp":datetime.now().isoformat(timespec="seconds"),
         "source":"vehicle","vehicle_id":vehicle_id,
         "emergency_type":emergency_type,
         "severity_score":severity["severity_score"],
         "severity_level":severity["severity_level"],
         "location":location,"message_type":"V2I_EMERGENCY_ALERT"}
    msg.update(calculate_trust(msg))
    return msg


from dataclasses import dataclass
@dataclass
class EmergencyRecord:
    vehicle_id:str
    emergency_type:str
    severity_score:float
    severity_level:str

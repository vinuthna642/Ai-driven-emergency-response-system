def calculate_trust(message):
    score=100.0
    if not message.get("vehicle_id"): score-=25
    if not message.get("emergency_type"): score-=25
    if not message.get("timestamp"): score-=15
    if not isinstance(message.get("severity_score",0),(int,float)): score-=20
    if message.get("source") not in ("vehicle","infrastructure","simulator"): score-=10
    score=max(0,min(100,score))
    level="Trusted" if score>=80 else "Review" if score>=50 else "Low Trust"
    return {"trust_score":score,"trust_level":level}

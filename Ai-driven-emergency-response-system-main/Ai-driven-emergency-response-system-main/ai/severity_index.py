def calculate_severity(data, emergency_type=None):
    emergency_type = emergency_type or data.get("emergency_type","Normal")
    base = {
        "Normal":0,"Collision":55,"Brake Failure":60,"Battery Fire":90,
        "Battery Overheating":65,"Flood":50,"Heavy Fog":35,
        "Obstacle Ahead":45,"Sensor Failure":55,"Tire Burst":60
    }.get(emergency_type,30)

    score = float(base)
    speed=float(data.get("speed",0))
    obstacle=float(data.get("obstacle_distance",100))
    temp=float(data.get("battery_temperature",25))
    if speed>70: score+=10
    elif speed>50: score+=5
    if obstacle<3: score+=15
    elif obstacle<8: score+=8
    if temp>100: score+=10
    elif temp>80: score+=5
    if data.get("weather") in ("Fog","Heavy Rain"): score+=5
    if data.get("road_condition") in ("Flooded","Poor"): score+=5

    score=min(100,round(score,1))
    level="Low" if score<35 else "Medium" if score<65 else "High" if score<85 else "Critical"
    return {"severity_score":score,"severity_level":level}

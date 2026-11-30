EMERGENCY_TYPES = [
    "Normal", "Collision", "Brake Failure", "Battery Fire",
    "Battery Overheating", "Flood", "Heavy Fog",
    "Obstacle Ahead", "Sensor Failure", "Tire Burst"
]

RESPONSE_ACTIONS = {
    "Normal": "Continue normal operation and monitor vehicle state.",
    "Collision": "Activate emergency alert, reduce speed safely, and request assistance.",
    "Brake Failure": "Activate hazard alert and initiate controlled emergency response.",
    "Battery Fire": "Stop safely if possible, isolate the vehicle, and issue high-priority alerts.",
    "Battery Overheating": "Reduce load, stop at a safe location, and issue thermal warning.",
    "Flood": "Reduce speed and avoid flooded road segments; recommend safe rerouting.",
    "Heavy Fog": "Reduce speed, increase caution, and warn nearby vehicles.",
    "Obstacle Ahead": "Reduce speed and recommend controlled avoidance or safe stop.",
    "Sensor Failure": "Enter degraded mode, reduce speed, and request diagnostic attention.",
    "Tire Burst": "Reduce speed, maintain control, and move toward a safe stopping area.",
}

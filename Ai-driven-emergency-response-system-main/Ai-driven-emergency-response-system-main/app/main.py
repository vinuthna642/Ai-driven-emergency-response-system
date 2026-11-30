from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel, Field

from services.sensor_simulator import (
    generate_sensor_data,
    simulate_sensor_data
)

from services.emergency_detector import (
    detect_emergency
)

from ai.emergency_classifier import (
    classify_emergency
)

from ai.severity_index import (
    calculate_severity
)

from ai.decision_engine import (
    recommend_response
)

from communication.v2v import (
    create_v2v_alert
)

from communication.v2i import (
    create_v2i_alert
)


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="AI Emergency Response System",
    description=(
        "Trust-Aware AI Emergency Response System "
        "for Autonomous Vehicles"
    ),
    version="1.0.0"
)


# ============================================================
# REQUEST MODEL
# ============================================================

class SensorRequest(BaseModel):

    emergency_type: str = "Normal"

    vehicle_id: Optional[str] = None

    speed: Optional[float] = Field(
        default=None,
        ge=0,
        le=150
    )


# ============================================================
# HOME
# ============================================================

@app.get("/")
def home():

    return {
        "project":
            "AI-Driven Emergency Response System",

        "status":
            "Running Successfully",

        "version":
            "1.0.0"
    }


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/health")
def health():

    return {
        "status": "Healthy",
        "backend": "FastAPI",
        "ai": "Available"
    }


# ============================================================
# NORMAL SENSOR DATA
# ============================================================

@app.get("/sensor-data")
def sensor_data():

    return generate_sensor_data()


# ============================================================
# SIMULATE SCENARIO
# ============================================================

@app.post("/simulate")
def simulate(request: SensorRequest):

    return simulate_sensor_data(
        emergency_type=request.emergency_type,
        vehicle_id=request.vehicle_id,
        speed=request.speed
    )


# ============================================================
# EMERGENCY DETECTION
# ============================================================

@app.post("/detect")
def detect(data: dict):

    return detect_emergency(data)


# ============================================================
# COMPLETE EMERGENCY RESPONSE PIPELINE
# ============================================================

@app.post("/recommend")
def recommend(data: dict):

    # --------------------------------------------------------
    # STEP 1: Emergency classification
    # --------------------------------------------------------

    classification = classify_emergency(
        data
    )

    emergency_type = classification[
        "emergency_type"
    ]


    # --------------------------------------------------------
    # STEP 2: Severity assessment
    # --------------------------------------------------------

    severity = calculate_severity(
        data,
        emergency_type
    )


    # --------------------------------------------------------
    # STEP 3: Decision engine
    # --------------------------------------------------------

    decision = recommend_response(
        emergency_type,
        severity["severity_level"],
        data
    )


    # --------------------------------------------------------
    # STEP 4: Location
    # --------------------------------------------------------

    location = {

        "latitude":
            data.get("gps_latitude"),

        "longitude":
            data.get("gps_longitude")
    }


    # --------------------------------------------------------
    # STEP 5: V2V alert
    # --------------------------------------------------------

    v2v_alert = create_v2v_alert(
        data.get(
            "vehicle_id",
            "UNKNOWN"
        ),
        emergency_type,
        severity,
        location
    )


    # --------------------------------------------------------
    # STEP 6: V2I alert
    # --------------------------------------------------------

    v2i_alert = create_v2i_alert(
        data.get(
            "vehicle_id",
            "UNKNOWN"
        ),
        emergency_type,
        severity,
        location
    )


    # --------------------------------------------------------
    # FINAL RESPONSE
    # --------------------------------------------------------

    return {

        "input": data,

        "classification":
            classification,

        "severity":
            severity,

        "decision":
            decision,

        "v2v_alert":
            v2v_alert,

        "v2i_alert":
            v2i_alert
    }
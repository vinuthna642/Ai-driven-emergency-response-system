import random
from datetime import datetime

from config.settings import (
    MIN_SPEED,
    MAX_SPEED,
    MIN_BATTERY_TEMP,
    MAX_BATTERY_TEMP,
    MIN_BRAKE_PRESSURE,
    MAX_BRAKE_PRESSURE,
    MIN_OBSTACLE_DISTANCE,
    MAX_OBSTACLE_DISTANCE,
    MIN_STEERING_ANGLE,
    MAX_STEERING_ANGLE,
    WEATHER_TYPES,
    TRAFFIC_LEVELS,
)


def _base_sensor_data(
    emergency_type="Normal",
    vehicle_id=None,
    speed=None,
    weather=None,
    road_condition=None
):
    """Create a realistic base vehicle sensor record."""

    if vehicle_id is None:
        vehicle_id = f"AV{random.randint(1, 999):03d}"

    if speed is None:
        speed = random.uniform(25, 65)

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "vehicle_id": vehicle_id,

        "speed": round(float(speed), 2),

        "acceleration": round(
            random.uniform(-1.5, 1.5), 2
        ),

        "brake_pressure": round(
            random.uniform(12, 25), 2
        ),

        "steering_angle": round(
            random.uniform(-8, 8), 2
        ),

        "battery_temperature": round(
            random.uniform(35, 55), 2
        ),

        "battery_voltage": round(
            random.uniform(360, 405), 2
        ),

        "obstacle_distance": round(
            random.uniform(35, 100), 2
        ),

        "weather": (
            weather
            if weather
            else "Clear"
        ),

        "road_condition": (
            road_condition
            if road_condition
            else "Dry"
        ),

        "traffic_density": random.choice(
            TRAFFIC_LEVELS
        ),

        "gps_latitude": round(
            16.50 + random.uniform(-0.05, 0.05),
            6
        ),

        "gps_longitude": round(
            80.65 + random.uniform(-0.05, 0.05),
            6
        ),

        "emergency_type": emergency_type,
    }


def generate_sensor_data():
    """
    Generate normal simulated vehicle sensor data.
    Kept for compatibility with the original project.
    """

    return _base_sensor_data(
        emergency_type="Normal"
    )


def simulate_sensor_data(
    emergency_type="Normal",
    vehicle_id=None,
    speed=None,
    weather=None,
    road_condition=None
):
    """
    Generate a simulated vehicle scenario
    for the selected emergency type.
    """

    data = _base_sensor_data(
        emergency_type=emergency_type,
        vehicle_id=vehicle_id,
        speed=speed,
        weather=weather,
        road_condition=road_condition
    )

    return apply_emergency_pattern(
        data,
        emergency_type
    )


def apply_emergency_pattern(
    data,
    emergency_type
):
    """
    Apply a distinctive sensor pattern
    for each emergency scenario.
    """

    # -------------------------------------------------
    # NORMAL
    # -------------------------------------------------
    if emergency_type == "Normal":

        data.update({
            "speed": round(
                random.uniform(30, 60), 2
            ),
            "acceleration": round(
                random.uniform(-1, 1), 2
            ),
            "brake_pressure": round(
                random.uniform(15, 25), 2
            ),
            "steering_angle": round(
                random.uniform(-8, 8), 2
            ),
            "battery_temperature": round(
                random.uniform(35, 55), 2
            ),
            "battery_voltage": round(
                random.uniform(380, 405), 2
            ),
            "obstacle_distance": round(
                random.uniform(40, 100), 2
            ),
            "weather": "Clear",
            "road_condition": "Dry",
        })

    # -------------------------------------------------
    # COLLISION
    # -------------------------------------------------
    elif emergency_type == "Collision":

        data.update({
            "speed": round(
                random.uniform(45, 90), 2
            ),
            "acceleration": round(
                random.uniform(-8, -4), 2
            ),
            "brake_pressure": round(
                random.uniform(20, 35), 2
            ),
            "steering_angle": round(
                random.uniform(-10, 10), 2
            ),
            "obstacle_distance": round(
                random.uniform(0.5, 3), 2
            ),
        })

    # -------------------------------------------------
    # BRAKE FAILURE
    # -------------------------------------------------
    elif emergency_type == "Brake Failure":

        data.update({
            "speed": round(
                random.uniform(65, 100), 2
            ),
            "acceleration": round(
                random.uniform(1, 3), 2
            ),
            "brake_pressure": round(
                random.uniform(0, 4), 2
            ),
            "steering_angle": round(
                random.uniform(-8, 8), 2
            ),
            "obstacle_distance": round(
                random.uniform(20, 70), 2
            ),
        })

    # -------------------------------------------------
    # BATTERY FIRE
    # -------------------------------------------------
    elif emergency_type == "Battery Fire":

        data.update({
            "speed": round(
                random.uniform(0, 30), 2
            ),
            "acceleration": round(
                random.uniform(-2, 0), 2
            ),
            "battery_temperature": round(
                random.uniform(100, 115), 2
            ),
            "battery_voltage": round(
                random.uniform(300, 350), 2
            ),
            "obstacle_distance": round(
                random.uniform(20, 80), 2
            ),
        })

    # -------------------------------------------------
    # BATTERY OVERHEATING
    # -------------------------------------------------
    elif emergency_type == "Battery Overheating":

        data.update({
            "speed": round(
                random.uniform(20, 55), 2
            ),
            "battery_temperature": round(
                random.uniform(70, 90), 2
            ),
            "battery_voltage": round(
                random.uniform(350, 375), 2
            ),
            "acceleration": round(
                random.uniform(-1, 0.5), 2
            ),
        })

    # -------------------------------------------------
    # FLOOD
    # -------------------------------------------------
    elif emergency_type == "Flood":

        data.update({
            "speed": round(
                random.uniform(10, 35), 2
            ),
            "acceleration": round(
                random.uniform(-2, 0), 2
            ),
            "brake_pressure": round(
                random.uniform(20, 35), 2
            ),
            "obstacle_distance": round(
                random.uniform(3, 20), 2
            ),
            "weather": "Heavy Rain",
            "road_condition": "Flooded",
        })

    # -------------------------------------------------
    # HEAVY FOG
    # -------------------------------------------------
    elif emergency_type == "Heavy Fog":

        data.update({
            "speed": round(
                random.uniform(15, 40), 2
            ),
            "acceleration": round(
                random.uniform(-1.5, 0), 2
            ),
            "obstacle_distance": round(
                random.uniform(8, 25), 2
            ),
            "weather": "Fog",
            "road_condition": "Wet",
        })

    # -------------------------------------------------
    # OBSTACLE AHEAD
    # -------------------------------------------------
    elif emergency_type == "Obstacle Ahead":

        data.update({
            "speed": round(
                random.uniform(35, 70), 2
            ),
            "acceleration": round(
                random.uniform(-4, -1), 2
            ),
            "brake_pressure": round(
                random.uniform(20, 35), 2
            ),
            "obstacle_distance": round(
                random.uniform(2, 6), 2
            ),
        })

    # -------------------------------------------------
    # SENSOR FAILURE
    # -------------------------------------------------
    elif emergency_type == "Sensor Failure":

        data.update({
            "speed": round(
                random.uniform(30, 65), 2
            ),
            "steering_angle": round(
                random.choice([-1, 1]) *
                random.uniform(35, 45),
                2
            ),
            "battery_voltage": round(
                random.uniform(330, 350), 2
            ),
            "obstacle_distance": round(
                random.uniform(25, 60), 2
            ),
        })

    # -------------------------------------------------
    # TIRE BURST
    # -------------------------------------------------
    elif emergency_type == "Tire Burst":

        data.update({
            "speed": round(
                random.uniform(45, 80), 2
            ),
            "acceleration": round(
                random.uniform(-5, -2), 2
            ),
            "steering_angle": round(
                random.choice([-1, 1]) *
                random.uniform(15, 30),
                2
            ),
            "brake_pressure": round(
                random.uniform(15, 30), 2
            ),
        })

    return data
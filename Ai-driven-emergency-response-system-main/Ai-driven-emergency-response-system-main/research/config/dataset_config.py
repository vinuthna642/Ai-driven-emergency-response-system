"""
=========================================================
Dataset Configuration
AI Emergency Response System for Autonomous Vehicles
=========================================================

This file contains all constants used for synthetic dataset generation.
Changing values here automatically updates the whole dataset generator.
"""

# =====================================================
# RANDOM SEED
# =====================================================

RANDOM_SEED = 42


# =====================================================
# DATASET SIZE
# =====================================================

INITIAL_DATASET_SIZE = 100      # First testing dataset
FINAL_DATASET_SIZE = 15000      # Final dataset


# =====================================================
# VEHICLE INFORMATION
# =====================================================

VEHICLE_ID_PREFIX = "AV"

TOTAL_VEHICLES = 100


# =====================================================
# SPEED LIMITS (km/h)
# =====================================================

MIN_SPEED = 0
MAX_SPEED = 120


# =====================================================
# BATTERY TEMPERATURE (°C)
# =====================================================

MIN_BATTERY_TEMP = 25
MAX_BATTERY_TEMP = 120


# =====================================================
# BATTERY VOLTAGE (Volts)
# =====================================================

MIN_BATTERY_VOLTAGE = 280
MAX_BATTERY_VOLTAGE = 420


# =====================================================
# BRAKE PRESSURE (PSI)
# =====================================================

MIN_BRAKE_PRESSURE = 0
MAX_BRAKE_PRESSURE = 35


# =====================================================
# STEERING ANGLE (Degrees)
# =====================================================

MIN_STEERING_ANGLE = -45
MAX_STEERING_ANGLE = 45


# =====================================================
# ACCELERATION (m/s²)
# =====================================================

MIN_ACCELERATION = -12
MAX_ACCELERATION = 5


# =====================================================
# OBSTACLE DISTANCE (Meters)
# =====================================================

MIN_OBSTACLE_DISTANCE = 0.5
MAX_OBSTACLE_DISTANCE = 100


# =====================================================
# GPS BOUNDARY
# (Simulation around Vijayawada)
# =====================================================

LATITUDE_MIN = 16.40
LATITUDE_MAX = 16.60

LONGITUDE_MIN = 80.55
LONGITUDE_MAX = 80.75


# =====================================================
# WEATHER CONDITIONS
# =====================================================

WEATHER_TYPES = [
    "Clear",
    "Rain",
    "Fog",
    "Storm"
]


# =====================================================
# ROAD CONDITIONS
# =====================================================

ROAD_CONDITIONS = [
    "Dry",
    "Wet",
    "Slippery"
]


# =====================================================
# TRAFFIC LEVELS
# =====================================================

TRAFFIC_LEVELS = [
    "Low",
    "Medium",
    "High"
]


# =====================================================
# EMERGENCY CLASSES
# =====================================================

EMERGENCY_CLASSES = [
    "Normal",
    "Brake Failure",
    "Collision",
    "Battery Overheating",
    "Battery Fire",
    "Obstacle Ahead",
    "Heavy Fog",
    "Flood Risk",
    "Sensor Failure",
    "Tire Burst"
]
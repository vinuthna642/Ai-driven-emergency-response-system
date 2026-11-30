"""
Global settings for the
AI Emergency Response System
"""

from pathlib import Path


# ============================================================
# PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"

MODEL_DIR = PROJECT_ROOT / "trained_models"

DATASET_PATH = DATA_DIR / "emergency_dataset.csv"

MODEL_PATH = MODEL_DIR / "emergency_classifier.joblib"


# Create required directories automatically
DATA_DIR.mkdir(
    parents=True,
    exist_ok=True
)

MODEL_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# VEHICLE SPEED
# ============================================================

MIN_SPEED = 0
MAX_SPEED = 120


# ============================================================
# BATTERY TEMPERATURE
# ============================================================

MIN_BATTERY_TEMP = 25
MAX_BATTERY_TEMP = 110


# ============================================================
# BRAKE PRESSURE
# ============================================================

MIN_BRAKE_PRESSURE = 0
MAX_BRAKE_PRESSURE = 35


# ============================================================
# OBSTACLE DISTANCE
# ============================================================

MIN_OBSTACLE_DISTANCE = 0.5
MAX_OBSTACLE_DISTANCE = 100


# ============================================================
# STEERING ANGLE
# ============================================================

MIN_STEERING_ANGLE = -45
MAX_STEERING_ANGLE = 45


# ============================================================
# WEATHER CONDITIONS
# ============================================================

WEATHER_TYPES = [
    "Clear",
    "Rain",
    "Fog",
    "Storm"
]


# ============================================================
# TRAFFIC DENSITY
# ============================================================

TRAFFIC_LEVELS = [
    "Low",
    "Medium",
    "High"
]
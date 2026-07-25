"""
Solar Vision AI — Central Configuration
"""
import os

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "trained_effnet_finetune.h5")
DATA_DIR   = os.path.join(BASE_DIR, "..", "Data")

# ── Model ──────────────────────────────────────────────────────────────────────
IMG_SIZE          = (224, 224)
CONFIDENCE_THRESH = 0.55   # below this → "uncertain / not a solar panel"

# ── Classes ────────────────────────────────────────────────────────────────────
# Must match the alphabetical order used by keras image_dataset_from_directory
CLASSES = [
    "Bird-drop",
    "Clean",
    "Dusty",
    "Electrical-damage",
    "Physical-Damage",
    "Snow-Covered",
]

DEFECTIVE_CLASSES = {"Bird-drop", "Dusty", "Electrical-damage", "Physical-Damage", "Snow-Covered"}
HEALTHY_CLASSES   = {"Clean"}

# ── App Meta ───────────────────────────────────────────────────────────────────
APP_TITLE    = "Solar Vision AI"
APP_SUBTITLE = "Intelligent Solar Panel Defect Detection & Diagnostics"
APP_ICON     = "☀️"

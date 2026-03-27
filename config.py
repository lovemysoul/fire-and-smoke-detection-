# ─────────────────────────────────────────
#  Fire & Smoke Detection – Configuration
# ─────────────────────────────────────────

CAMERA_ID = 0                        # 0 = built-in laptop webcam
CONFIDENCE_THRESHOLD = 0.45          # Minimum confidence to trigger alert
MODEL_PATH = "models/fire_smoke_model.pt"  # Path to YOLOv8 weights
LOG_PATH = "logs/detections.log"     # Where detection logs are saved
SNAPSHOT_DIR = "snapshots/"          # Where alert snapshots are saved

# Display
WINDOW_NAME = "Fire & Smoke Detection"
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# Alerts
ALERT_SOUND = True                   # Play beep sound on detection
SAVE_SNAPSHOTS = True                # Save frame image when detected
SNAPSHOT_COOLDOWN = 5                # Seconds between consecutive snapshots

# Class names expected from your model
# If using a custom model, update these to match its labels
CLASS_NAMES = {
    0: "fire",
    1: "smoke"
}

# Bounding box colors (BGR format for OpenCV)
CLASS_COLORS = {
    "fire":  (0, 60, 255),    # Red-orange
    "smoke": (180, 180, 180), # Gray
}
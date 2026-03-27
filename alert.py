# ─────────────────────────────────────────
#  Fire & Smoke Detection – Alert System
# ─────────────────────────────────────────

import os
import time
import logging
import cv2
from datetime import datetime
import config

# ── Logging setup ──────────────────────────────────────────────────────────────
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename=config.LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s  |  %(levelname)s  |  %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger("FireSmokeAlert")

# ── Snapshot cooldown tracker ──────────────────────────────────────────────────
_last_snapshot_time = 0


class AlertSystem:
    def __init__(self):
        os.makedirs(config.SNAPSHOT_DIR, exist_ok=True)
        self._last_alert_time = 0
        self._last_snapshot_time = 0

    def trigger(self, frame, detections):
        """
        Central trigger: logs, plays sound, saves snapshot.

        Args:
            frame: current BGR frame from webcam
            detections: list of detection dicts
        """
        labels = [d["label"] for d in detections]
        confs  = [f"{d['confidence']:.0%}" for d in detections]
        summary = ", ".join(f"{l}({c})" for l, c in zip(labels, confs))

        # Log every detection
        logger.warning(f"DETECTION — {summary}")
        print(f"[ALERT] {datetime.now().strftime('%H:%M:%S')}  —  {summary}")

        # Sound alert (throttled to every 3 seconds)
        now = time.time()
        if config.ALERT_SOUND and (now - self._last_alert_time) >= 3:
            self._play_sound()
            self._last_alert_time = now

        # Snapshot (throttled by SNAPSHOT_COOLDOWN)
        if config.SAVE_SNAPSHOTS and (now - self._last_snapshot_time) >= config.SNAPSHOT_COOLDOWN:
            self._save_snapshot(frame, labels)
            self._last_snapshot_time = now

    def _play_sound(self):
        """
        Play a system beep. Uses winsound on Windows, os.system on Linux/macOS.
        """
        try:
            import winsound
            winsound.Beep(1000, 400)   # 1000 Hz, 400 ms
        except ImportError:
            try:
                os.system("printf '\\a'")  # Terminal bell on Linux/macOS
            except Exception:
                pass

    def _save_snapshot(self, frame, labels):
        """Save current frame to snapshots/ with timestamp."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        label_str = "_".join(set(labels))
        filename = os.path.join(config.SNAPSHOT_DIR, f"{label_str}_{timestamp}.jpg")
        cv2.imwrite(filename, frame)
        logger.info(f"Snapshot saved: {filename}")
        print(f"[SNAPSHOT] Saved → {filename}")

    def log_info(self, message):
        """Log a general info message."""
        logger.info(message)
# ─────────────────────────────────────────
#  Fire & Smoke Detection – Main Entry
# ─────────────────────────────────────────
#
#  Run:  python main.py
#  Quit: press Q in the video window
# ──────────────────────────────────────────

import cv2
import time
import config
from fire_detector import FireSmokeDetector
from alert import AlertSystem
from utils import draw_detections, draw_status, resize_frame


def main():
    print("=" * 50)
    print("  🔥  Fire & Smoke Detection System")
    print("=" * 50)
    print(f"  Camera ID   : {config.CAMERA_ID}")
    print(f"  Confidence  : {config.CONFIDENCE_THRESHOLD}")
    print(f"  Model       : {config.MODEL_PATH}")
    print("  Press  Q  to quit")
    print("=" * 50)

    # ── Initialise components ─────────────────────────────────────────────────
    detector = FireSmokeDetector()
    alert    = AlertSystem()
    alert.log_info("System started.")

    # ── Open webcam ───────────────────────────────────────────────────────────
    cap = cv2.VideoCapture(config.CAMERA_ID)
    if not cap.isOpened():
        print(f"[ERROR] Cannot open camera ID {config.CAMERA_ID}.")
        print("        Check that your webcam is connected and not in use.")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH,  config.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)

    # ── FPS tracking ──────────────────────────────────────────────────────────
    prev_time = time.time()
    fps = 0.0

    print("\n[INFO] Camera opened. Starting detection loop…\n")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Failed to grab frame. Exiting.")
            break

        # ── Run detection ──────────────────────────────────────────────────
        _, detections = detector.predict(frame)

        # ── Trigger alerts if anything found ─────────────────────────────
        if detector.is_dangerous(detections):
            alert.trigger(frame, detections)

        # ── Annotate frame ────────────────────────────────────────────────
        frame = draw_detections(frame, detections)

        # FPS calculation
        curr_time = time.time()
        fps = 1.0 / max(curr_time - prev_time, 1e-6)
        prev_time = curr_time

        frame = draw_status(frame, detections, fps=fps)

        # ── Display ───────────────────────────────────────────────────────
        cv2.imshow(config.WINDOW_NAME, frame)

        # Quit on Q key
        if cv2.waitKey(1) & 0xFF == ord("q"):
            print("\n[INFO] Q pressed — shutting down.")
            break

    # ── Cleanup ───────────────────────────────────────────────────────────────
    cap.release()
    cv2.destroyAllWindows()
    alert.log_info("System stopped.")
    print("[INFO] Done.")


if __name__ == "__main__":
    main()
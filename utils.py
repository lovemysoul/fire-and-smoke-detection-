# ─────────────────────────────────────────
#  Fire & Smoke Detection – Utilities
# ─────────────────────────────────────────

import cv2
import config


def draw_detections(frame, detections):
    """
    Draw bounding boxes and labels on the frame.

    Args:
        frame: BGR image (numpy array)
        detections: list of detection dicts from detector.predict()

    Returns:
        frame with annotations drawn on it
    """
    for det in detections:
        label = det["label"]
        conf = det["confidence"]
        x1, y1, x2, y2 = det["bbox"]

        color = config.CLASS_COLORS.get(label, (255, 255, 0))

        # Bounding box
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness=2)

        # Label background
        text = f"{label.upper()}  {conf:.0%}"
        (text_w, text_h), baseline = cv2.getTextSize(
            text, cv2.FONT_HERSHEY_DUPLEX, 0.7, 1
        )
        cv2.rectangle(
            frame,
            (x1, y1 - text_h - baseline - 6),
            (x1 + text_w + 6, y1),
            color,
            thickness=-1,
        )

        # Label text
        cv2.putText(
            frame,
            text,
            (x1 + 3, y1 - 5),
            cv2.FONT_HERSHEY_DUPLEX,
            0.7,
            (255, 255, 255),
            1,
            cv2.LINE_AA,
        )

    return frame


def draw_status(frame, detections, fps=None):
    """
    Draw a status banner at the top of the frame.

    Args:
        frame: BGR image
        detections: list of detection dicts
        fps: optional float to display FPS
    """
    h, w = frame.shape[:2]

    if detections:
        labels = set(d["label"] for d in detections)
        status_text = "⚠  DETECTED: " + ", ".join(l.upper() for l in labels)
        banner_color = (0, 30, 200)
    else:
        status_text = "✔  MONITORING — No Threat"
        banner_color = (30, 130, 30)

    # Banner background
    cv2.rectangle(frame, (0, 0), (w, 40), banner_color, -1)

    # Status text
    cv2.putText(
        frame,
        status_text,
        (12, 28),
        cv2.FONT_HERSHEY_DUPLEX,
        0.75,
        (255, 255, 255),
        1,
        cv2.LINE_AA,
    )

    # FPS counter (top-right)
    if fps is not None:
        fps_text = f"FPS: {fps:.1f}"
        (fw, _), _ = cv2.getTextSize(fps_text, cv2.FONT_HERSHEY_DUPLEX, 0.6, 1)
        cv2.putText(
            frame,
            fps_text,
            (w - fw - 12, 28),
            cv2.FONT_HERSHEY_DUPLEX,
            0.6,
            (200, 200, 200),
            1,
            cv2.LINE_AA,
        )

    return frame


def resize_frame(frame, width=None, height=None):
    """Resize frame while maintaining aspect ratio."""
    h, w = frame.shape[:2]
    if width and not height:
        ratio = width / w
        return cv2.resize(frame, (width, int(h * ratio)))
    elif height and not width:
        ratio = height / h
        return cv2.resize(frame, (int(w * ratio), height))
    elif width and height:
        return cv2.resize(frame, (width, height))
    return frame
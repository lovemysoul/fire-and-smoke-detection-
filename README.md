# 🔥 Fire & Smoke Detection System

Real-time fire and smoke detection using your laptop webcam and YOLOv8.

---

## 📁 Project Structure

```
fire-smoke-detection/
├── main.py            # Entry point — run this
├── detector.py        # YOLOv8 inference engine
├── alert.py           # Sound alerts, snapshot saving, logging
├── utils.py           # Drawing bounding boxes and status UI
├── config.py          # All settings in one place
├── requirements.txt   # Python dependencies
├── models/            # Place your .pt model file here
├── logs/              # Auto-generated detection logs
└── snapshots/         # Auto-saved alert screenshots
```

---

## ⚡ Quick Start

### 1. Create & activate virtual environment
```bash
python -m venv venv

# Windows
C

# macOS / Linux
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get a fire/smoke detection model
Download a trained YOLOv8 fire/smoke `.pt` model from:
- [Roboflow Universe – Fire Detection](https://universe.roboflow.com/search?q=fire+smoke+detection)

Place the downloaded file at:
```
models/fire_smoke_model.pt
```

> **Note:** If no custom model is found, the system falls back to base YOLOv8n  
> which detects general objects — you'll want a fire-specific model for real use.

### 4. Run
```bash
python main.py
```
Press **Q** to quit the detection window.

---

## ⚙️ Configuration (`config.py`)

| Setting | Default | Description |
|---|---|---|
| `CAMERA_ID` | `0` | `0` = built-in laptop webcam |
| `CONFIDENCE_THRESHOLD` | `0.45` | Lower = more sensitive, higher = fewer false positives |
| `ALERT_SOUND` | `True` | Beep on detection |
| `SAVE_SNAPSHOTS` | `True` | Save frame image on detection |
| `SNAPSHOT_COOLDOWN` | `5` | Seconds between saved snapshots |

---

## 📝 Logs & Snapshots

- Detection logs → `logs/detections.log`
- Alert screenshots → `snapshots/fire_YYYYMMDD_HHMMSS.jpg`

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| Camera won't open | Change `CAMERA_ID` to `1` or `2` in `config.py` |
| Too many false positives | Raise `CONFIDENCE_THRESHOLD` to `0.6` |
| Misses real fire/smoke | Lower `CONFIDENCE_THRESHOLD` to `0.35` |
| Slow / laggy | Use `yolov8n.pt` (nano model — fastest) |
import os
import cv2
import numpy as np
from ultralytics import YOLO
import config

class FireSmokeDetector:
    def __init__(self):
        model_path = config.MODEL_PATH
        if os.path.exists(model_path):
            print(f'[INFO] Loading custom model: {model_path}')
            self.model = YOLO(model_path)
        else:
            print('[WARNING] Custom model not found. Using base YOLOv8n.')
            self.model = YOLO('yolov8n.pt')
        self.confidence = config.CONFIDENCE_THRESHOLD
        self.class_names = config.CLASS_NAMES
        self.class_colors = config.CLASS_COLORS

    def predict(self, frame):
        results = self.model(frame, conf=self.confidence, verbose=False)
        detections = []
        for result in results:
            boxes = result.boxes
            if boxes is None:
                continue
            for box in boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                xyxy = box.xyxy[0].cpu().numpy().astype(int)
                label = self.class_names.get(cls_id, f'class_{cls_id}')
                detections.append({'label': label, 'confidence': conf, 'bbox': xyxy})
        return results, detections

    def is_dangerous(self, detections):
        return len(detections) > 0

    def get_labels(self, detections):
        return set(d['label'] for d in detections)

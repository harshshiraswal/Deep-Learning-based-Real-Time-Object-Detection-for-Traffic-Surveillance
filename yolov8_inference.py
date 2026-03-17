# yolov8_inference.py
import cv2
import time
import yaml
from ultralytics import YOLO
import numpy as np
from utils import EnhancedCentroidTracker, draw_trails
from vehicle_counter import MultiLineCounter
from datetime import datetime

print("🚀 Starting Traffic Surveillance System...")

# Load configuration
with open("config.yaml", 'r') as f:
    config = yaml.safe_load(f)

print("📦 Loading YOLO model...")
model = YOLO(config['model_path'])
tracker = EnhancedCentroidTracker(
    max_disappeared=config['max_disappeared'],
    max_distance=config['max_distance']
)
counter = MultiLineCounter(
    config['counting_lines'],
    config['line_directions']
)

def process_frame(frame):
    """Process a single frame and return processed frame with counts"""
    # YOLO inference
    results = model.predict(
        source=[frame], 
        conf=config['confidence_threshold'],
        verbose=False
    )[0]
    
    # Extract detections
    rects = []
    if hasattr(results, 'boxes') and results.boxes is not None:
        boxes = results.boxes.xyxy.cpu().numpy()
        class_ids = results.boxes.cls.cpu().numpy().astype(int)
        confs = results.boxes.conf.cpu().numpy()
        
        for box, cls_id, conf in zip(boxes, class_ids, confs):
            if cls_id in config['target_classes'] and conf >= config['confidence_threshold']:
                x1, y1, x2, y2 = map(int, box)
                rects.append((x1, y1, x2, y2))
                
                # Draw bounding box
                color = config['class_colors'].get(cls_id, (255, 255, 255))
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                label = f"{config['class_names'].get(cls_id, 'Unknown')} {conf:.2f}"
                cv2.putText(frame, label, (x1, y1-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
    
    # Update tracker and counter
    objects = tracker.update(rects)
    counts = counter.update(objects)
    
    # Draw trails and lines
    draw_trails(frame, tracker)
    counter.draw_lines(frame)
    
    return frame, counts, len(objects)

def run_webcam():
    """Run surveillance with webcam"""
    print("📹 Opening webcam...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Cannot open webcam!")
        return
    
    print("✅ Webcam opened successfully!")
    print("🎮 Controls: Press 'q' to quit")
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("❌ Can't receive frame. Exiting...")
                break
            
            # Process frame
            processed_frame, counts, object_count = process_frame(frame)
            
            # Add info overlay
            h, w = frame.shape[:2]
            overlay = processed_frame.copy()
            cv2.rectangle(overlay, (10, 10), (300, 100), (0, 0, 0), -1)
            processed_frame = cv2.addWeighted(overlay, 0.7, processed_frame, 0.3, 0)
            
            info_text = [
                f"Objects: {object_count}",
                f"Total Count: {sum(counts)}",
                f"Time: {datetime.now().strftime('%H:%M:%S')}"
            ]
            
            y_offset = 40
            for text in info_text:
                cv2.putText(processed_frame, text, (20, y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                y_offset += 25
            
            # Show frame
            cv2.imshow("Traffic Surveillance - Press 'q' to quit", processed_frame)
            
            # Handle key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    except KeyboardInterrupt:
        print("⏹️ Interrupted by user")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print(f"🎯 Final count: {sum(counter.counts)} vehicles")
        print("✅ Cleanup completed")

if __name__ == "__main__":
    run_webcam()
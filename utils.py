# utils.py
import numpy as np
from collections import OrderedDict, defaultdict
import cv2

class EnhancedCentroidTracker:
    def __init__(self, max_disappeared=50, max_distance=75):
        self.next_object_id = 0
        self.objects = OrderedDict()
        self.disappeared = OrderedDict()
        self.trails = defaultdict(list)
        self.max_disappeared = max_disappeared
        self.max_distance = max_distance

    def register(self, centroid):
        self.objects[self.next_object_id] = centroid
        self.disappeared[self.next_object_id] = 0
        self.trails[self.next_object_id] = [centroid]
        self.next_object_id += 1

    def deregister(self, object_id):
        if object_id in self.objects:
            del self.objects[object_id]
        if object_id in self.disappeared:
            del self.disappeared[object_id]
        if object_id in self.trails:
            del self.trails[object_id]

    def update(self, rects):
        if len(rects) == 0:
            # Mark all objects as disappeared
            for object_id in list(self.disappeared.keys()):
                self.disappeared[object_id] += 1
                if self.disappeared[object_id] > self.max_disappeared:
                    self.deregister(object_id)
            return self.objects

        input_centroids = []
        for (startX, startY, endX, endY) in rects:
            cX = int((startX + endX) / 2.0)
            cY = int((startY + endY) / 2.0)
            input_centroids.append((cX, cY))

        if len(self.objects) == 0:
            # Register all if no existing objects
            for centroid in input_centroids:
                self.register(centroid)
        else:
            # Match existing objects with new detections
            object_ids = list(self.objects.keys())
            object_centroids = list(self.objects.values())

            # Simple matching - find closest object for each detection
            for centroid in input_centroids:
                min_dist = float('inf')
                min_id = None
                
                for object_id, obj_centroid in self.objects.items():
                    dist = np.linalg.norm(np.array(obj_centroid) - np.array(centroid))
                    if dist < min_dist and dist < self.max_distance:
                        min_dist = dist
                        min_id = object_id
                
                if min_id is not None:
                    # Update existing object
                    self.objects[min_id] = centroid
                    self.disappeared[min_id] = 0
                    self.trails[min_id].append(centroid)
                    # Keep trail length manageable
                    if len(self.trails[min_id]) > 10:
                        self.trails[min_id].pop(0)
                else:
                    # Register new object
                    self.register(centroid)

            # Mark unmatched objects as disappeared
            for object_id in list(self.disappeared.keys()):
                if object_id in self.objects:
                    self.disappeared[object_id] += 1
                    if self.disappeared[object_id] > self.max_disappeared:
                        self.deregister(object_id)

        return self.objects

def draw_trails(frame, tracker):
    """Draw movement trails for tracked objects"""
    for object_id, trail in tracker.trails.items():
        if len(trail) > 1:
            # Draw trail lines
            for i in range(1, len(trail)):
                cv2.line(frame, trail[i-1], trail[i], (0, 255, 255), 2)
            
            # Draw current position
            cv2.circle(frame, trail[-1], 4, (0, 255, 0), -1)
            
            # Draw ID
            cv2.putText(frame, f"ID {object_id}", (trail[-1][0] + 10, trail[-1][1]), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
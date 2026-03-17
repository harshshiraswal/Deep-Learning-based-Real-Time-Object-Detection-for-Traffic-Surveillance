# vehicle_counter.py
import cv2
from collections import defaultdict

class MultiLineCounter:
    def __init__(self, lines, directions):
        self.lines = lines
        self.directions = directions
        self.counts = [0] * len(lines)
        self.counted_ids = [set() for _ in lines]
        self.last_positions = {}
        
    def update(self, objects):
        """Update counts based on object movements"""
        for object_id, centroid in objects.items():
            if object_id not in self.last_positions:
                self.last_positions[object_id] = centroid
                continue
                
            prev_pos = self.last_positions[object_id]
            curr_pos = centroid
            
            # Check each counting line
            for i, line in enumerate(self.lines):
                if object_id not in self.counted_ids[i]:
                    line_y = line[0][1]  # Get y-coordinate of the line
                    # Check if object crossed downward through the line
                    if prev_pos[1] < line_y and curr_pos[1] >= line_y:
                        self.counts[i] += 1
                        self.counted_ids[i].add(object_id)
                        print(f"🚗 Vehicle {object_id} counted! Total: {self.counts[i]}")
            
            self.last_positions[object_id] = curr_pos
        
        return self.counts
    
    def draw_lines(self, frame):
        """Draw counting lines on frame"""
        for i, line in enumerate(self.lines):
            color = (0, 0, 255)  # Red color for counting line
            
            # Convert line points to tuples (fix for YAML list format)
            pt1 = tuple(line[0])  # Convert [x,y] to (x,y)
            pt2 = tuple(line[1])  # Convert [x,y] to (x,y)
            
            cv2.line(frame, pt1, pt2, color, 3)
            
            # Add count text
            mid_x = (pt1[0] + pt2[0]) // 2
            mid_y = pt1[1] - 20
            cv2.putText(frame, f"Count: {self.counts[i]}", 
                       (mid_x - 50, mid_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
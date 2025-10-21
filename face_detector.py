#!/usr/bin/env python
# -*- coding: utf-8 -*-

import cv2
import mediapipe as mp

# =========================================
# MediaPipe Initialization
# =========================================
# Use mp.solutions.face_detection instead of mp.solutions.hands
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

# Initialize FaceDetection object
# model_selection=1: Use full-range model for far-distance detection
# min_detection_confidence: Set minimum detection confidence
face_detection = mp_face_detection.FaceDetection(
    model_selection=1, 
    min_detection_confidence=0.5 # detection confidence
)

# =========================================
# Camera Connection
# =========================================
# Use default camera (index 0) for reliability
cap = cv2.VideoCapture(0)          
# cap = cv2.VideoCapture("hand.mp4") # Video file (commented out) 

print("Starting camera stream - Press ESC to exit.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("Could not read frame. Check camera connection.")
        break 

    # Flip horizontally (selfie view)
    image = cv2.flip(image, 1)

    # Convert BGR to RGB (required for MediaPipe)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Perform face detection
    result = face_detection.process(image_rgb)

    # Display face detection results
    if result.detections:
        for detection in result.detections:
            # Use draw_detection to draw bounding box and keypoints
            mp_drawing.draw_detection(image, detection)

    # Display screen
    cv2.imshow('MediaPipe Face Detector', image)

    # Exit with ESC key
    if cv2.waitKey(5) & 0xFF == 27:
        print("Exiting.")
        break

# =========================================
# Exit Handling
# =========================================
cap.release()
cv2.destroyAllWindows()
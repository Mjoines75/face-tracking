import cv2
import serial
import time
import numpy as np
from collections import deque

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(0)
Arduino_data = serial.Serial("COM3", 9600)
time.sleep(2)

face_history = deque(maxlen=5)

def send_data(x, y, w, h):
    co_ords = f"{x}, {y}\r"
    Arduino_data.write(co_ords.encode())
    print(co_ords)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    faces = face_cascade.detectMultiScale(gray, 1.1, 8, minSize=(60, 60))

    for (x, y, w, h) in faces:
        face_history.append((x, y, w, h))

    if face_history:
        avg_x, avg_y, avg_w, avg_h = np.mean(face_history, axis=0).astype(int)
        center_x = int(avg_x + avg_w / 2)
        center_y = int(avg_y + avg_h / 2)
        cv2.rectangle(frame, (avg_x, avg_y), (avg_x + avg_w, avg_y + avg_h), (0, 255, 0), 2)
        cv2.circle(frame, (center_x, center_y), 5, (0, 0, 255), -1)
        send_data(center_x, center_y, avg_w, avg_h)

    cv2.imshow('Face Detection', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
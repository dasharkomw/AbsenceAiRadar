import csv
import os
from datetime import datetime

import cv2
from ultralytics import YOLO

MIN_SECONDS = 5          
LOG_FILE = "absences.csv"


def log_absence(name, start, end):
    seconds = (end - start).total_seconds()
    if seconds < MIN_SECONDS:
        return
    new_file = not os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["name", "absent_from", "absent_to", "seconds"])
        writer.writerow([
            name,
            start.strftime("%Y-%m-%d %H:%M:%S"),
            end.strftime("%Y-%m-%d %H:%M:%S"),
            int(seconds),
        ])


model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)
ok, frame = cap.read()

posts = {}
for name in ["Ali", "Sara", "Omar"]:
    x, y, width, height = cv2.selectROI(f"Draw post: {name}", frame)
    posts[name] = (x, y, x + width, y + height)
cv2.destroyAllWindows()

absent_since = {name: None for name in posts}

while True:
    ok, frame = cap.read()
    if not ok:
        break

    boxes = model(frame, classes=[0], verbose=False)[0].boxes.xyxy.tolist()
    centers = [((a + c) / 2, (b + d) / 2) for a, b, c, d in boxes]

    for name, (x1, y1, x2, y2) in posts.items():
        present = any(x1 <= cx <= x2 and y1 <= cy <= y2 for cx, cy in centers)

        if not present:
            if absent_since[name] is None:
                absent_since[name] = datetime.now()
        else:
            if absent_since[name] is not None:
                log_absence(name, absent_since[name], datetime.now())
                absent_since[name] = None

        color = (0, 255, 0) if present else (0, 0, 255)
        if present:
            label = f"{name}: PRESENT"
        else:
            label = f"{name}: ABSENT since {absent_since[name]:%H:%M:%S}"
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        cv2.putText(frame, label, (x1, y1 - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    cv2.imshow("Posts", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

now = datetime.now()
for name, start in absent_since.items():
    if start is not None:
        log_absence(name, start, now)

cap.release()
cv2.destroyAllWindows()
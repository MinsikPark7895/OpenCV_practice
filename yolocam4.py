from ultralytics import YOLO
import cv2
import time

model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture('test.mp4')

if not cap.isOpened():
    print("Error")
    exit()

prev_time = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model.predict(source = frame, save=False, verbose=False)

    for box in results[0].boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cls = int(box.cls[0]) # tensor(, 1)
        conf = float(box.conf[0])
        label = f'{model.names[cls]}{conf:.2f}'

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 0), 2)
        cv2.rectangle(frame, (x1, y1), (x1 + len(label) * 10 + 20, y1 - 25), (0, 0, 0), -1)
        cv2.putText(frame, label, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.imshow('yolo', frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

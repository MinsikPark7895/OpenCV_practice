from ultralytics import YOLO
import cv2
import time

model=YOLO('yolov8n.pt')

##print(model.names)
##model.predict(source='bus2.jpg', classes=[2,5], show=True, save=True)
#model.predict(source='test.mp4', save=True)

cap = cv2.VideoCapture('test.mp4')

if not cap.isOpened():
   print('Error')
   exit()

prev_time = 0

while True:
    ret, frame = cap.read()
    if not ret:
       break

    results = model.predict(source=frame, save=False, verbose=False)
    annotated_frame = results[0].plot()

    cur_time = time.time()
    fps = 1 / (cur_time - prev_time)
    prev_time = cur_time

    cv2.putText(annotated_frame, f'FPS:{fps:.2f}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow('FPS', annotated_frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

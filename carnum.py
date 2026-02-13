from ultralytics import YOLO

model = YOLO('license_plate_detector.pt')

results = model.predict(source='car3.jpg', save=False)

for result in results:
    if result.boxes is not None:
        boxes = result.boxes
        for box in boxes:
            xyxy = box.xyxy[0].tolist()
            print(f"번호판 위치 좌표 : {xyxy}")


from ultralytics import YOLO

model = YOLO('yolov8n.pt')

results = model.predict(source='bus2.jpg')

for result in results:
    boxes = result.boxes
    print(f"이미지 크기:{result.orig_shape}")
    print(f"검출된 객체 수:{len(boxes)}")
    for box in boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        xyxy = box.xyxy[0].tolist()
        class_name = model.names[cls_id]

        print(f"클래스 : {class_name}, 신뢰도 : {conf:.2f}, 바운딩 박스 : {xyxy}")

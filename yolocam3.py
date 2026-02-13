from ultralytics import YOLO
import cv2


model = YOLO('yolov8n.pt')

results = model.predict(source='bus2.jpg')

def draw_text_on_image(image, text, box):
    y_pos = int(box[1]) - 10 if int(box[1]) > 20 else int(box[1]) + 25
    cv2.putText(image, text, (int(box[0]), y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
    return image


for result in results:
    img = result.plot()

    for box in result.boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        xyxy = box.xyxy[0].tolist()
        class_name = model.names[cls_id]

        text = f"{class_name} : {conf:.2f}"
        img  = draw_text_on_image(img, text, xyxy)

    cv2.imwrite('result_text.jpg', img)

print('결과 이미지가 저장되었습니다')

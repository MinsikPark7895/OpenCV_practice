from ultralytics import YOLO
import pytesseract
import cv2

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

model = YOLO('license_plate_detector.pt')

image_path = 'car3.jpg'

image = cv2.imread(image_path)
results = model.predict(source=image_path, save=False)

for result in results:
    if result.boxes is not None:
        boxes = result.boxes
        for box in boxes:
            x1, y1, x2, y2 = [int(i) for i in box.xyxy[0].tolist()]

            plate_image = image[y1:y2, x1:x2]
            text = pytesseract.image_to_string(plate_image, lang='kor+eng', config='--psm 6 --oem 3')
            cleaned_text = "".join(text.split()).replace('','')
            print(f"인식된 번호판 텍스트 : {cleaned_text}")

            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(image, cleaned_text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

            
cv2.imshow("License Plate Recognition", image)
cv2.waitKey(0)
cv2.destroyAllWindows()

import cv2
import easyocr

image = cv2.imread('image.jpg')
image = cv2.resize(image, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

height, width = image.shape[:2]
plate_roi = image[int(height*0.6):int(height*0.85), int(width*0.2):int(width*0.8)]

reader = easyocr.Reader(['th', 'en'])
result = reader.readtext(plate_roi)

for bbox, text, prob in result:
    print(f"ข้อความ: {text} (ความมั่นใจ: {prob:.2f})")

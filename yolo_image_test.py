# yolo_image_test.py
from ultralytics import YOLO
import cv2
import os

# 1) Modeli yükle (ilk çalıştırmada otomatik indirir)
model = YOLO("yolo11n.pt")  # küçük ve hızlı model

# 2) Test resminin yolunu ayarla
IMAGE_PATH = os.path.join("images", "test1.jpg")

if not os.path.exists(IMAGE_PATH):
    raise FileNotFoundError(f"Resim bulunamadı: {IMAGE_PATH}")

# 3) Resmi oku
img = cv2.imread(IMAGE_PATH)

# 4) YOLO ile tahmin al
results = model(img)

# 5) Annotated (kutulu) görüntüyü al
annotated_frame = results[0].plot()  # numpy array (BGR formatında)

# 6) Ekranda göster
cv2.imshow("SafeVision PPE - Image Test", annotated_frame)
cv2.waitKey(0)
cv2.destroyAllWindows()


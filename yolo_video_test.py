from ultralytics import YOLO
import cv2
import os

VIDEO_PATH = os.path.join("videos", "test_video.mp4")

def preprocess_frame(frame):
    """
    Basit preprocessing:
    - 1280x720'a resize
    - Hafif blur
    """
    frame = cv2.resize(frame, (1280, 720))
    frame = cv2.GaussianBlur(frame, (3, 3), 0)
    return frame

def main():
    if not os.path.exists(VIDEO_PATH):
        raise FileNotFoundError(f"Video bulunamadı: {VIDEO_PATH}")

    model = YOLO("yolo11n.pt")

    cap = cv2.VideoCapture(VIDEO_PATH)
    if not cap.isOpened():
        print("Video açılamadı!")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Video bitti veya frame okunamadı.")
            break

        # 🔹 Preprocess
        frame = preprocess_frame(frame)

        results = model(frame, verbose=False)
        annotated_frame = results[0].plot()

        cv2.imshow("SafeVision PPE - Video + Preprocess", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()


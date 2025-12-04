from ultralytics import YOLO
import cv2

from config import CAMERAS, FRAME_WIDTH, FRAME_HEIGHT, CONFIDENCE_THRESHOLD


def preprocess_frame(frame):
    """
    Basit preprocessing:
    - FRAME_WIDTH x FRAME_HEIGHT'e resize
    - Hafif blur
    """
    frame = cv2.resize(frame, (FRAME_WIDTH, FRAME_HEIGHT))
    frame = cv2.GaussianBlur(frame, (3, 3), 0)
    return frame


def open_rtsp_capture(rtsp_url, camera_name="camera"):
    print(f"🔌 {camera_name} için RTSP bağlantısı açılıyor...")
    cap = cv2.VideoCapture(rtsp_url)
    if not cap.isOpened():
        print(f"❌ {camera_name}: RTSP akışına bağlanılamadı! URL: {rtsp_url}")
        return None
    print(f"✅ {camera_name}: RTSP akışına bağlanıldı.")
    return cap


def main():
    # Config'ten ilk kamerayı seç
    if not CAMERAS:
        print("config.py içindeki CAMERAS sözlüğü boş, önce kameraları tanımla.")
        return

    camera_names = list(CAMERAS.keys())
    current_name = camera_names[0]
    rtsp_url = CAMERAS[current_name]

    # 1) YOLO modelini yükle
    model = YOLO("yolo11n.pt")

    # 2) RTSP bağlantısını aç
    cap = open_rtsp_capture(rtsp_url, current_name)
    if cap is None:
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print(f"⚠️ {current_name}: frame okunamadı, yeniden bağlanmayı deniyorum...")
            cap.release()
            cap = open_rtsp_capture(rtsp_url, current_name)
            if cap is None:
                break
            continue

        # 3) Preprocess
        frame = preprocess_frame(frame)

        # 4) YOLO tahmini
        results = model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
        annotated_frame = results[0].plot()

        # 5) Göster
        window_title = f"SafeVision PPE - {current_name}"
        cv2.imshow(window_title, annotated_frame)

        # q'ya basınca çık
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            print("ℹ️ Çıkış istendi, kapanıyor...")
            break

    if cap is not None:
        cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()


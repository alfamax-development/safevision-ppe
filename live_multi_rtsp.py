# live_multi_rtsp.py  — Hızlı V1 (preprocess yok)

from ultralytics import YOLO
import cv2

from config import CAMERAS, FRAME_WIDTH, FRAME_HEIGHT, CONFIDENCE_THRESHOLD


def preprocess_frame(frame):
    """
    Sadece temel resize yapan hızlı versiyon.
    Hiçbir filtre yok → maksimum FPS.
    """
    return cv2.resize(frame, (FRAME_WIDTH, FRAME_HEIGHT))


def open_rtsp_capture(rtsp_url, camera_name):
    print(f"🔌 {camera_name} için RTSP bağlantısı açılıyor...")
    cap = cv2.VideoCapture(rtsp_url)
    if not cap.isOpened():
        print(f"❌ {camera_name}: RTSP akışına bağlanılamadı! URL: {rtsp_url}")
        return None
    print(f"✅ {camera_name}: RTSP akışına bağlanıldı.")
    return cap


def main():
    camera_names = list(CAMERAS.keys())
    if not camera_names:
        print("Hiç kamera tanımlı değil. config.py içindeki CAMERAS sözlüğünü doldur.")
        return

    current_index = 0
    current_name = camera_names[current_index]
    current_url = CAMERAS[current_name]

    # YOLO11 small daha iyi doğruluk sağlar, hız da iyi
    model = YOLO("yolo11s.pt")

    cap = open_rtsp_capture(current_url, current_name)
    if cap is None:
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print(f"⚠️ {current_name}: frame okunamadı, yeniden bağlanmayı deniyorum...")
            cap.release()
            cap = open_rtsp_capture(current_url, current_name)
            if cap is None:
                break
            continue

        # Hızlı preprocess
        frame = preprocess_frame(frame)

        # YOLO tahmini
        results = model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
        annotated_frame = results[0].plot()

        window_title = f"SafeVision PPE - {current_name}"
        cv2.imshow(window_title, annotated_frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            print("ℹ️ Çıkış istendi, kapanıyor...")
            break

        elif key == ord("n"):
            if current_index >= len(camera_names) - 1:
                print(f"➡️ Zaten SON kameradasın: {current_name}")
                continue

            print("➡️ Sonraki kameraya geçiliyor...")
            cap.release()
            current_index += 1
            current_name = camera_names[current_index]
            current_url = CAMERAS[current_name]
            cap = open_rtsp_capture(current_url, current_name)
            if cap is None:
                break

        elif key == ord("p"):
            if current_index <= 0:
                print(f"⬅️ Zaten İLK kameradasın: {current_name}")
                continue

            print("⬅️ Önceki kameraya dönülüyor...")
            cap.release()
            current_index -= 1
            current_name = camera_names[current_index]
            current_url = CAMERAS[current_name]
            cap = open_rtsp_capture(current_url, current_name)
            if cap is None:
                break

    if cap is not None:
        cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()


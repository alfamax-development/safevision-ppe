# config.py

# ─────────────────────────────────────────────
# Kamera tanımları
# Key = kamera adı (pencerede göreceğin isim)
# Value = RTSP URL
# Format:
#   rtsp://admin:Alfa5647@IP:554/cam/realmonitor?channel=1&subtype=0
# ─────────────────────────────────────────────

CAMERAS = {
    "cam226": "rtsp://admin:Alfa5647@192.168.1.226:554/cam/realmonitor?channel=1&subtype=0",
    "cam227": "rtsp://admin:Alfa5647@192.168.1.227:554/cam/realmonitor?channel=1&subtype=0",
    "cam228": "rtsp://admin:Alfa5647@192.168.1.228:554/cam/realmonitor?channel=1&subtype=0",
    "cam229": "rtsp://admin:Alfa5647@192.168.1.229:554/cam/realmonitor?channel=1&subtype=0",
    "cam230": "rtsp://admin:Alfa5647@192.168.1.230:554/cam/realmonitor?channel=1&subtype=0",
    "cam231": "rtsp://admin:Alfa5647@192.168.1.231:554/cam/realmonitor?channel=1&subtype=0",
    "cam232": "rtsp://admin:Alfa5647@192.168.1.232:554/cam/realmonitor?channel=1&subtype=0",
    "cam235": "rtsp://admin:Alfa5647@192.168.1.235:554/cam/realmonitor?channel=1&subtype=0",
    "cam236": "rtsp://admin:Alfa5647@192.168.1.236:554/cam/realmonitor?channel=1&subtype=0",
    "cam237": "rtsp://admin:Alfa5647@192.168.1.237:554/cam/realmonitor?channel=1&subtype=0",
    "cam240": "rtsp://admin:Alfa5647@192.168.1.240:554/cam/realmonitor?channel=1&subtype=0",
    "cam241": "rtsp://admin:Alfa5647@192.168.1.241:554/cam/realmonitor?channel=1&subtype=0",
    "cam242": "rtsp://admin:Alfa5647@192.168.1.242:554/cam/realmonitor?channel=1&subtype=0",
    "cam244": "rtsp://admin:Alfa5647@192.168.1.244:554/cam/realmonitor?channel=1&subtype=0",
    "cam245": "rtsp://admin:Alfa5647@192.168.1.245:554/cam/realmonitor?channel=1&subtype=0",
    "cam247": "rtsp://admin:Alfa5647@192.168.1.247:554/cam/realmonitor?channel=1&subtype=0",
    "cam248": "rtsp://admin:Alfa5647@192.168.1.248:554/cam/realmonitor?channel=1&subtype=0",
    "cam249": "rtsp://admin:Alfa5647@192.168.1.249:554/cam/realmonitor?channel=1&subtype=0",
}

# ─────────────────────────────────────────────
# YOLO / görüntü ayarları
# ─────────────────────────────────────────────

# 0.5 üzeri güven skoruna sahip tespitleri dikkate al
CONFIDENCE_THRESHOLD = 0.5

# Frame boyutu (preprocess sırasında buna resize ediyoruz)
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720


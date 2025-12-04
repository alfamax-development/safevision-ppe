# SafeVision PPE

Basit bir FastAPI tabanlı PPE portalı. Docker ile ya da lokal Python ortamında çalıştırabilir, RTSP kameralarınızı `config.py` üzerinden tanımlayabilirsiniz.

## Gereksinimler
- Docker + Docker Compose (tercih edilen hızlı kurulum)
- veya Python 3.11 ve `pip` (lokal çalışma için)

## Hızlı Başlangıç (Docker)
```bash
docker compose up -d
# Çalıştığını kontrol
docker compose ps
```
Uygulama: http://localhost:3003 (aynı ağdaki başka cihazdan erişmek için host IP’nizi kullanın).

## Lokal Çalıştırma (Python)
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

export SAFEVISION_USER=admin
export SAFEVISION_PASS=admin123
export SAFEVISION_SECRET=changeme-safevision-secret
uvicorn app.main:app --reload --host 0.0.0.0 --port 3003
```

## Konfigürasyon
- Kamera listesi ve görüntü ayarları: `config.py` (RTSP URL’leri burada).
- Giriş bilgileri ve session secret: env değişkenleri
  - `SAFEVISION_USER` / `SAFEVISION_PASS`
  - `SAFEVISION_SECRET` (prod’da güçlü bir değer verin)
- Varsayılan port: `3003` (Docker’da `ports: "3003:3003"`).

## Geliştirme Notları
- Statik dosyalar: `app/static`
- Şablonlar: `app/templates`
- Oturum & auth yardımcıları: `app/auth.py`
- .gitignore hazır: `venv/`, `__pycache__/`, `.env` vb. repo dışı.

## Temizleme / Loglar
```bash
# Container ve ağı durdur/sil
docker compose down

# Logları izle
docker compose logs -f
```

## Sorun Giderme
- Port 3003 doluysa: `ports` satırını değiştirip yeniden `docker compose up -d` çalıştırın.
- RTSP erişim hatası: `config.py` içindeki URL’leri ve ağ erişimini kontrol edin.

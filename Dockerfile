# Python base image
FROM python:3.11-slim

# Çalışma dizini
WORKDIR /app

# Sistem bağımlılıkları (opencv için)
RUN apt-get update && apt-get install -y \
    libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Proje dosyaları
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Varsayılan env (istersen docker-compose ile override edersin)
ENV SAFEVISION_USER=admin
ENV SAFEVISION_PASS=admin123
ENV SAFEVISION_SECRET=changeme-safevision-secret

EXPOSE 3003

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3003"]


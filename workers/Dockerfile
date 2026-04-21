# Sử dụng Python 3.11 slim để tối ưu dung lượng
FROM python:3.11-slim as builder

WORKDIR /app

# Cài đặt công cụ build và thư viện hệ thống cho xử lý Video/AI
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    ffmpeg \
    libsm6 \
    libxext6 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements riêng của worker
COPY workers/requirements.txt .

# Cài đặt dependencies vào prefix
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# --- Stage 2: Production ---
FROM python:3.11-slim

WORKDIR /app

# Cài đặt runtime dependencies (FFmpeg là bắt buộc để Whisper/YOLO hoạt động)
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    libsm6 \
    libxext6 \
    && rm -rf /var/lib/apt/lists/*

# Copy thư viện từ stage builder
COPY --from=builder /install /usr/local

# Copy toàn bộ mã nguồn của worker
COPY workers/ .

# Chạy với user không có quyền root để bảo mật
RUN adduser --disabled-password --gecos '' workeruser
USER workeruser

# Lệnh chạy sẽ được ghi đè bởi docker-compose (worker, beat, hoặc trend)
CMD ["celery", "-A", "tasks", "worker", "--loglevel=info"]
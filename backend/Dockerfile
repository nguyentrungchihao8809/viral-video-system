# --- Stage 1: Builder ---
FROM python:3.11-slim as builder

WORKDIR /app

# Cài đặt các công cụ build cần thiết
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy file dependency từ folder backend
COPY backend/requirements.txt .

# Install dependencies vào thư mục tạm
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# --- Stage 2: Final Image ---
FROM python:3.11-slim

WORKDIR /app

# Copy các thư viện đã build từ stage 1
COPY --from=builder /install /usr/local

# Copy mã nguồn backend
COPY backend/ .

# Tạo user không có quyền root để tăng tính bảo mật cho API Gateway
RUN adduser --disabled-password --gecos '' appuser
USER appuser

# Expose cổng 8000 cho FastAPI
EXPOSE 8000

# Lệnh khởi chạy với Uvicorn
# --proxy-headers: Quan trọng khi chạy sau Nginx
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers"]
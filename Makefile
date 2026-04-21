# Makefile chuẩn cho Monorepo

.PHONY: dev-up dev-down migrate seed init-ai

# Khởi động toàn bộ hệ thống
dev-up:
	docker compose up -d

# Tắt hệ thống
dev-down:
	docker compose down

# Chạy migration database
migrate:
	cd backend && alembic upgrade head

# Nạp dữ liệu mẫu
seed:
	python -m backend.seed

# Khởi tạo Vector DB
init-ai:
	python backend/init_qdrant.py

# Kiểm tra log của backend
logs:
	docker compose logs -f fastapi
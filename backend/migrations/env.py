import os
import sys
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# --- LƯU Ý QUAN TRỌNG: Phải insert path TRƯỚC KHI import models ---
# Lấy đường dẫn thư mục 'backend' (thư mục cha của 'migrations')
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models import Base  # Bây giờ Python mới tìm thấy models.py

# Truy cập cấu hình từ alembic.ini
config = context.config

# Thiết lập Logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# --- SỬA DÒNG NÀY ---
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

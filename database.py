from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from typing import AsyncGenerator
import os
from dotenv import load_dotenv

load_dotenv()

# URL для асинхронного SQLite [citation:1][citation:7]
# Формат: "sqlite+aiosqlite:///путь_к_файлу.db"
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "sqlite+aiosqlite:///./blog.db"  # по умолчанию
)

# Создаем асинхронный движок [citation:7][citation:10]
engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # Логировать SQL запросы (полезно для отладки)
    future=True,  # Использовать API будущего (SQLAlchemy 2.0 стиль)
)

# Создаем фабрику асинхронных сессий [citation:8]
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False  # Чтобы можно было работать с объектом после commit
)

# Базовый класс для моделей
Base = declarative_base()

# Зависимость для получения сессии БД [citation:1][citation:7]
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Создает и управляет жизненным циклом сессии БД.
    Используется как зависимость в FastAPI.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()  # Автоматический commit при успехе
        except Exception:
            await session.rollback()  # Откат при ошибке
            raise
        finally:
            await session.close()  # Всегда закрываем сессию

# Функция для создания таблиц [citation:7][citation:8]
async def init_db():
    """Создает все таблицы в базе данных"""
    async with engine.begin() as conn:
        # run_sync позволяет выполнять синхронный код (create_all) в асинхронном контексте
        await conn.run_sync(Base.metadata.create_all)
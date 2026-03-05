from fastapi import APIRouter, Depends
from shema.posts import PostCreate
from database import AsyncSession, get_db
from models.posts import Post
from sqlalchemy import select
import crud

router = APIRouter()

# Определяем первый endpoint
@router.get("/")
async def root():
    return {"message": "Hello, FastAPI!"}

@router.get("/posts/")
async def get_posts(db: AsyncSession = Depends(get_db)):
    query = select(Post).order_by(Post.created_at.desc())
    result = await db.execute(query)
    posts = result.scalars().all()

    return posts

@router.get("/posts/{id}/")
async def get_post(id: int):
    return {"post_id": id}

@router.post("/posts/")
async def create_post(
    post_data: PostCreate,
    db: AsyncSession = Depends(get_db)
):
    """Создать пост"""
    return await crud.create_post(db, post_data)
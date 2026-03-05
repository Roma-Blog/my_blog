from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from models.posts import Post
from shema.posts import PostCreate

async def create_post(db: AsyncSession, post_data: PostCreate):
    # 1. Проверяем уникальность slug
    existing = await db.execute(
        select(Post).where(Post.slug == post_data.slug)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=400,
            detail=f"Пост со slug '{post_data.slug}' уже существует"
        )
    
    # 2. Создаем пост
    db_post = Post(
        slug=post_data.slug,
        title=post_data.title,
        body=post_data.body,
    )
    
    db.add(db_post)
    await db.commit()
    await db.refresh(db_post)
    return db_post
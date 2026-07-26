from typing import Optional
from fastapi import Header, HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.engine import get_db
from backend.models.user import User
from backend.repositories.base_repository import BaseRepository
from sqlalchemy import select


DEV_USER_ID = "00000000-0000-0000-0000-000000000001"
DEV_USER_EMAIL = "developer@applai.local"


async def get_current_user(
    authorization: Optional[str] = Header(None),
    db: AsyncSession = Depends(get_db)
) -> User:
    """Dev Authentication Stub dependency ensuring a valid user exists for all requests."""
    # Find or create default dev user
    result = await db.execute(select(User).where(User.id == DEV_USER_ID))
    user = result.scalars().first()
    
    if not user:
        user = User(
            id=DEV_USER_ID,
            email=DEV_USER_EMAIL,
            full_name="Principal Engineer",
            hashed_password="dev_stub_hash",
            is_active=True,
        )
        db.add(user)
        await db.commit()
        await db.refresh(user)

    return user

"""
Database query functions.
Provides async functions for user management and statistics.
"""

from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from app.database.models import User
from app.database.engine import async_session


async def add_user(user_id: int, username: str | None = None) -> bool:
    """
    Add a new user to the database.
    
    Args:
        user_id: Telegram user ID
        username: Telegram username (optional)
    
    Returns:
        True if user was added, False if user already exists
    """
    async with async_session() as session:
        try:
            new_user = User(user_id=user_id, username=username)
            session.add(new_user)
            await session.commit()
            print(f"✅ New user registered: {user_id} (@{username})")
            return True
        except IntegrityError:
            # User already exists (duplicate primary key)
            await session.rollback()
            return False


async def get_user_count() -> int:
    """
    Get the total number of registered users.
    
    Returns:
        Total count of users in database
    """
    async with async_session() as session:
        result = await session.execute(select(func.count(User.user_id)))
        count = result.scalar()
        return count


async def get_all_user_ids() -> list[int]:
    """
    Get list of all user IDs for newsletter broadcasting.
    
    Returns:
        List of all user IDs in database
    """
    async with async_session() as session:
        result = await session.execute(select(User.user_id))
        user_ids = [row[0] for row in result.fetchall()]
        return user_ids

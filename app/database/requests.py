from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from app.database.models import User
from app.database.engine import async_session


async def add_user(user_id: int, username: str | None = None) -> bool:
    async with async_session() as session:
        try:
            new_user = User(user_id=user_id, username=username)
            session.add(new_user)
            await session.commit()
            print(f"✅ New user registered: {user_id} (@{username})")
            return True
        except IntegrityError:
            await session.rollback()
            return False


async def get_user_count() -> int:
    async with async_session() as session:
        result = await session.execute(select(func.count(User.user_id)))
        count = result.scalar()
        return count


async def get_all_user_ids() -> list[int]:
    async with async_session() as session:
        result = await session.execute(select(User.user_id))
        user_ids = [row[0] for row in result.fetchall()]
        return user_ids

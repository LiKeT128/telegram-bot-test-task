"""
SQLAlchemy models for the Telegram bot database.
Defines the User table structure.
"""

from datetime import datetime
from sqlalchemy import BigInteger, String, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Base class for all database models"""
    pass


class User(Base):
    """
    User model for storing Telegram user information.
    
    Attributes:
        user_id: Telegram user ID (primary key)
        username: Telegram username (optional)
        registered_at: Timestamp when user was registered
    """
    __tablename__ = "users"
    
    user_id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    username: Mapped[str] = mapped_column(String(255), nullable=True)
    registered_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    
    def __repr__(self) -> str:
        return f"User(user_id={self.user_id}, username={self.username})"

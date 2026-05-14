from sqlalchemy import column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database.base import Base


class User(Base):
    __tablename__ = "users"

    id = column(Integer, primary_key=True, index=True)
    email = column(String, unique=True, index=True)
    password = column(String)
    role = column(String, default="user")
    created_at = column(DateTime, default=datetime.utcnow)
    updated_at = column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    blogs = relationship("Post", back_populates="author", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', role='{self.role}')>"

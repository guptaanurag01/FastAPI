from sqlalchemy import column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database.base import Base


class Blog(Base):
    __tablename__ = "blogs"

    id = column(Integer, primary_key=True, index=True)
    title = column(String, unique=True, index=True)
    slug = column(String, unique=True, index=True)
    content = column(Text)
    author_id = column(Integer, ForeignKey("users.id"))
    created_at = column(DateTime, default=datetime.utcnow)
    updated_at = column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    author = relationship("User", back_populates="blogs")

    def __repr__(self):
        return f"<Blog(id={self.id}, title='{self.title}')>"
    updated_at = column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    blogs = relationship("Post", back_populates="author", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', role='{self.role}')>"

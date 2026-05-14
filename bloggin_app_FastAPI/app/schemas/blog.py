from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional

class BlogCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, example="My First Blog Post")
    content: str = Field(..., min_length=1, example="This is the content of my first blog post.")
    
class BlogOut(BlogCreate):
    id: int
    title: str
    slug: str
    content: str
    author_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        
class PaginatedParams(BaseModel):
    skip: Optional[int] = Field(0, ge=0, description="Page number")
    limit: Optional[int] = Field(10, ge=1, le=100, description="Number of items per page")
    
    
class PaginatedResponse(BaseModel):
    total: int
    items: list
    skip: int
    limit: int
    has_more: bool
    
class DeleteBlogResponse(BaseModel):
    message: str = Field(..., example="Blog post deleted successfully.")
    deleted_blog: int
from pydantic import BaseModel
from datetime import date

class MovieBase(BaseModel):
    title: str
    genre: str
    watch_date: date

class MovieCreate(MovieBase):
    pass

class Movie(MovieBase):
    id: int
    image_path: str

    class Config:
        from_attributes = True

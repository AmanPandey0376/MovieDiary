from sqlalchemy import Column, Integer, String, Date
from database import Base

class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    genre = Column(String)
    watch_date = Column(Date)
    image_path = Column(String)  # Path to stored image file

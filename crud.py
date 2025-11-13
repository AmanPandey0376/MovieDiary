from sqlalchemy.orm import Session
from models import Movie
from schemas import MovieCreate

def get_movies(db: Session):
    return db.query(Movie).all()

def create_movie(db: Session, movie: MovieCreate, image_path: str):
    db_movie = Movie(**movie.dict(), image_path=image_path)
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie

def delete_movie(db: Session, movie_id: int):
    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if movie:
        db.delete(movie)
        db.commit()
    return movie

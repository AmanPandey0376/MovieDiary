from fastapi import FastAPI, Depends, File, UploadFile, Form
from sqlalchemy.orm import Session
import shutil
from datetime import datetime
import os

from database import SessionLocal, engine
from models import Base
import crud, schemas

app = FastAPI(title="🎬 Movie Diary API")

# Create DB tables
Base.metadata.create_all(bind=engine)

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Root route - prevents 404 on "/"
@app.get("/")
def read_root():
    return {
        "message": "🎬 Welcome to the Movie Diary API!",
        "docs": "Visit /docs to access Swagger UI and test endpoints.",
        "endpoints": {
            "create_movie": "POST /movies/",
            "get_movies": "GET /movies/",
            "delete_movie": "DELETE /movies/{movie_id}"
        }
    }

# Create Movie
@app.post("/movies/", response_model=schemas.Movie)
async def create_movie(
    title: str = Form(...),
    genre: str = Form(...),
    watch_date: str = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Save uploaded image to static/images folder
    os.makedirs("static/images", exist_ok=True)
    image_filename = f"static/images/{datetime.now().strftime('%Y%m%d%H%M%S')}_{image.filename}"
    with open(image_filename, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    movie_data = schemas.MovieCreate(title=title, genre=genre, watch_date=watch_date)
    return crud.create_movie(db=db, movie=movie_data, image_path=image_filename)

# Get all movies
@app.get("/movies/", response_model=list[schemas.Movie])
def read_movies(db: Session = Depends(get_db)):
    return crud.get_movies(db)

# Delete a movie
@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = crud.delete_movie(db, movie_id)
    if not movie:
        return {"error": "Movie not found"}
    return {"message": "Deleted successfully"}

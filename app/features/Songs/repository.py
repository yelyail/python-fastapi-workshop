from typing import Sequence
from sqlalchemy import Select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from .models import Song


class SongRepository:
    """
    All DB access lives here
    """

    def __init__(self, db: Session):
        self.db = db

    def create(self, *, name: str, genre: str | None, length: int) -> Song:
        obj = Song(name=name, genre=genre, length=length)
        self.db.add(obj)

        try:
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise

        self.db.refresh(obj)
        return obj

    def get(self, song_id: int) -> Song | None:
        return self.db.get(Song, song_id)

    def get_by_name(self, song_name: str) -> Song | None:
        stmt = Select(Song).where(Song.name == song_name).limit(1)
        return self.db.execute(stmt).scalars().first()

    def list(
        self, *, q: str | None = None, limit: int = 20, offset: int = 0
    ) -> Sequence[Song]:
        stmt = Select(Song).order_by(Song.id.desc())
        if q:
            stmt = stmt.filter(Song.name.ilike(f"%{q}%"))
        return self.db.execute(stmt.limit(limit).offset(offset)).scalars().all()

    def update(
        self, song_id: int, *, name: str, genre: str | None, length: int
    ) -> Song | None:
        obj = self.get(song_id)
        if not obj:
            return None
        obj.name = name
        obj.genre = genre
        obj.length = length
        try:
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise
        self.db.refresh(obj)
        return obj

    def delete(self, song_id: int) -> bool:
        obj = self.get(song_id)
        if not obj:
            return False
        self.db.delete(obj)
        self.db.commit()
        return True

from sqlalchemy import Integer, String, DECIMAL, NUMERIC
from sqlalchemy.orm import Mapped, mapped_column
from db import db

class Book(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(64), unique=False)
    author: Mapped[str] = mapped_column(String(64))
    price: Mapped[float] = mapped_column(NUMERIC(precision= 2))
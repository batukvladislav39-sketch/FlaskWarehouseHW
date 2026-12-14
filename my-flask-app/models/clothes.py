from sqlalchemy import Integer, String, DECIMAL, NUMERIC
from sqlalchemy.orm import Mapped, mapped_column
from db import db

class Clothes(db.Model):
    id: Mapped[int] = mapped_column(primary_key= True)
    name: Mapped[str] = mapped_column(String(64))
    brand: Mapped[str] = mapped_column(String(64))
    size: Mapped[str] = mapped_column(String(64))
    color: Mapped[str] = mapped_column(String(64))
    price: Mapped[float] = mapped_column(NUMERIC(precision= 2))

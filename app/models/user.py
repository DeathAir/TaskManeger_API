import datetime

from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime

from app.database import Base


class Task(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    email = Column(String, nullable=False, unique=True)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


    def __repr__(self):
        return f"User('{self.name}', '{self.email}', '{self.hashed_password}')"

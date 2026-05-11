import datetime

from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime

from app.database import Base


class Task(Base):
    __tablename__ = "task"

    id_task = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    description = Column(Text)
    status = Column(String)
    priority = Column(Integer)
    created_by = Column(Integer, ForeignKey("user.id"), nullable=False)
    assigned_to = Column(Integer, ForeignKey("user.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.now)

    def __repr__(self):
        return f"<Task {self.id}, name='{self.title}'>"
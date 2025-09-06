from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    text = Column(String(512), nullable=False)
    completed = Column(Boolean, default=False, nullable=False)

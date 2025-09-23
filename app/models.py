from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Space(Base):
    __tablename__ = "spaces"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(128), nullable=False)

    tasks = relationship("Task", back_populates="space", cascade="all, delete-orphan")


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    text = Column(String(512), nullable=False)
    completed = Column(Boolean, default=False, nullable=False)

    space_id = Column(Integer, ForeignKey("spaces.id"), nullable=False)
    space = relationship("Space", back_populates="tasks")
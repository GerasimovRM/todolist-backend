from pydantic import BaseModel, Field


class TaskBase(BaseModel):
    text: str = Field(min_length=1, max_length=512)
    completed: bool = False


class TaskCreate(BaseModel):
    text: str = Field(min_length=1, max_length=512)


class TaskRead(TaskBase):
    id: int

    class Config:
        from_attributes = True

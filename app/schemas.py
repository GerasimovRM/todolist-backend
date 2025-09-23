from pydantic import BaseModel, Field


class SpaceBase(BaseModel):
    name: str = Field(min_length=1, max_length=128)


class SpaceCreate(SpaceBase):
    pass


class SpaceRead(SpaceBase):
    id: int

    class Config:
        from_attributes = True


class TaskBase(BaseModel):
    text: str = Field(min_length=1, max_length=512)
    completed: bool = False


class TaskCreate(TaskBase):
    pass


class TaskRead(TaskBase):
    id: int
    space_id: int

    class Config:
        from_attributes = True

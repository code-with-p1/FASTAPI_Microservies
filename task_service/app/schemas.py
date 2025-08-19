from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    username: str

class Task(TaskCreate):
    id: int

    class Config:
        from_attributes = True
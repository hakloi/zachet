from pydantic import BaseModel, Field, ConfigDict
# from sqlalchemy.sql.annotation import Annotated
from datetime import datetime
from typing import Annotated, Optional
from enum import Enum

class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"

TitleType = Annotated[str, Field(min_length=1, max_length=200)]
DescriptionType = Annotated[Optional[str], Field(None)]
StatusType = Annotated[str, Field(pattern="^(todo|in_progress|done)$")]
UserIdType = Annotated[int, Field(gt=0)]
IdType = Annotated[int, Field(gt=0)]

class TaskBase(BaseModel):
    title: TitleType
    description: DescriptionType
    status: TaskStatus 
    user_id: UserIdType

class TaskCreate(TaskBase):
    pass

# поля опциональные
class TaskUpdate(BaseModel):
    title: Optional[TitleType] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    user_id: Optional[UserIdType] = None

class TaskOut(TaskBase):
    model_config = ConfigDict(from_attributes=True)
    id: IdType
    created_at: datetime


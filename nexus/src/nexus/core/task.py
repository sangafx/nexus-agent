from typing import Optional, Any
from pydantic import BaseModel

class Task(BaseModel):
    id: str
    description: str
    status: str = "pending"
    result: Optional[Any] = None

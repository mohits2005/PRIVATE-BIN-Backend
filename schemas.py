from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class PasteCreate(BaseModel):

    content: str
    expires_in: Optional[int] = None
    one_time: bool = False
    password: Optional[str] = None

class PasteResponse(BaseModel):
    id: int
    content: str
    created_at: datetime
    expires_at: Optional[datetime]


    model_config = ConfigDict(from_attributes=True)

class PasteAccess(BaseModel):
    password: Optional[str] = None
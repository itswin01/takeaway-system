from pydantic import BaseModel
from typing import Optional

class MenuCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    available: bool = True

class MenuResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    available: bool

    class Config:
        orm_mode = True

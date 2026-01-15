from pydantic import BaseModel
from typing import List
from datetime import datetime

class OrderCreate(BaseModel):
    menu_item_ids: List[int]

class OrderResponse(BaseModel):
    id: int
    total_amount: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

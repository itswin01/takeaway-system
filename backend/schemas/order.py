from pydantic import BaseModel
from typing import List

class OrderCreate(BaseModel):
    menu_item_ids: List[int]

class OrderResponse(BaseModel):
    id: int
    total_amount: float
    status: str

    class Config:
        orm_mode = True

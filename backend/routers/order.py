from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import SessionLocal
from dependencies import get_db, get_current_user
from models.order import Order
from models.menu import MenuItem
from models.user import User
from schemas.order import OrderCreate, OrderResponse

router = APIRouter(prefix="/orders", tags=["Orders"])

# ----------------------------
# CUSTOMER: Place Order
# ----------------------------
@router.post("/", response_model=OrderResponse)
def place_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not order.menu_item_ids:
        raise HTTPException(status_code=400, detail="No items selected")

    items = db.query(MenuItem).filter(MenuItem.id.in_(order.menu_item_ids)).all()

    if len(items) != len(order.menu_item_ids):
        raise HTTPException(status_code=400, detail="Invalid menu item")

    total = sum(item.price for item in items)

    new_order = Order(
        user_id=current_user.id,
        total_amount=total
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order


# ----------------------------
# CUSTOMER: View Own Orders
# ----------------------------
@router.get("/my", response_model=List[OrderResponse])
def my_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Order).filter(Order.user_id == current_user.id).all()


from utils.roles import admin_only

# ----------------------------
# ADMIN: View All Orders
# ----------------------------
@router.get("/all", response_model=List[OrderResponse])
def all_orders(
    db: Session = Depends(get_db),
    admin: User = Depends(admin_only)
):
    return db.query(Order).all()


# ----------------------------
# ADMIN: Update Order Status
# ----------------------------
@router.put("/{order_id}/status", response_model=OrderResponse)
def update_order_status(
    order_id: int,
    status: str,
    db: Session = Depends(get_db),
    admin: User = Depends(admin_only)
):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = status
    db.commit()
    db.refresh(order)

    return order

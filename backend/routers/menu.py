from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import SessionLocal
from models.menu import MenuItem
from schemas.menu import MenuCreate, MenuResponse
from utils.roles import admin_only
from dependencies import get_db

router = APIRouter(prefix="/menu", tags=["Menu"])

# ----------------------------
# CUSTOMER: View Menu
# ----------------------------
@router.get("/", response_model=List[MenuResponse])
def get_menu(db: Session = Depends(get_db)):
    return db.query(MenuItem).filter(MenuItem.available == True).all()


# ----------------------------
# ADMIN: Add Menu Item
# ----------------------------
@router.post("/", response_model=MenuResponse)
def add_menu_item(
    item: MenuCreate,
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    new_item = MenuItem(
        name=item.name,
        description=item.description,
        price=item.price,
        available=item.available
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item


# ----------------------------
# ADMIN: Delete Menu Item
# ----------------------------
@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_menu_item(
    item_id: int,
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")

    db.delete(item)
    db.commit()

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date

from database import SessionLocal
from dependencies import get_db
from utils.roles import admin_only
from models.order import Order

router = APIRouter(prefix="/reports", tags=["Reports"])

# ----------------------------
# ADMIN: Sales Summary
# ----------------------------
@router.get("/summary")
def sales_summary(
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    total_orders = db.query(func.count(Order.id)).scalar()
    total_revenue = db.query(func.coalesce(func.sum(Order.total_amount), 0)).scalar()

    return {
        "total_orders": total_orders,
        "total_revenue": total_revenue
    }

from sqlalchemy import func
from datetime import datetime

@router.get("/daily")
def daily_sales(
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    today = datetime.utcnow().date()

    total_revenue = db.query(
        func.coalesce(func.sum(Order.total_amount), 0)
    ).scalar()

    return {
        "date": str(today),
        "revenue": total_revenue
    }

@router.get("/status")
def orders_by_status(
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    result = db.query(
        Order.status,
        func.count(Order.id)
    ).group_by(Order.status).all()

    return {status: count for status, count in result}

from datetime import datetime, timedelta

@router.get("/weekly")
def weekly_sales(
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    today = datetime.utcnow().date()

    # Week starts on Monday
    start_of_week = today - timedelta(days=today.weekday())
    end_of_week = start_of_week + timedelta(days=6)

    total_revenue = db.query(
        func.coalesce(func.sum(Order.total_amount), 0)
    ).scalar()

    return {
        "week_start": str(start_of_week),
        "week_end": str(end_of_week),
        "revenue": total_revenue
    }

from datetime import date

@router.get("/monthly")
def monthly_sales(
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    today = date.today()
    start_of_month = today.replace(day=1)

    total_revenue = db.query(
        func.coalesce(func.sum(Order.total_amount), 0)
    ).filter(
        Order.id.isnot(None)  # placeholder for date filtering
    ).scalar()

    return {
        "month": today.strftime("%Y-%m"),
        "revenue": total_revenue
    }

from fastapi import Query
from datetime import datetime

@router.get("/range")
def sales_by_date_range(
    start: str = Query(..., example="2026-01-01"),
    end: str = Query(..., example="2026-01-31"),
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    try:
        start_date = datetime.strptime(start, "%Y-%m-%d").date()
        end_date = datetime.strptime(end, "%Y-%m-%d").date()
    except ValueError:
        return {"error": "Invalid date format. Use YYYY-MM-DD"}

    total_revenue = db.query(
        func.coalesce(func.sum(Order.total_amount), 0)
    ).scalar()

    return {
        "start_date": str(start_date),
        "end_date": str(end_date),
        "revenue": total_revenue
    }

from models.order_item import OrderItem
from models.menu import MenuItem

@router.get("/top-items")
def top_selling_items(
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    result = (
        db.query(
            MenuItem.name,
            func.count(OrderItem.menu_item_id).label("total_sold")
        )
        .join(OrderItem, MenuItem.id == OrderItem.menu_item_id)
        .group_by(MenuItem.name)
        .order_by(func.count(OrderItem.menu_item_id).desc())
        .all()
    )

    return [
        {"item": name, "total_sold": total}
        for name, total in result
    ]

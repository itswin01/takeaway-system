from fastapi import FastAPI
from database import Base, engine
from models.user import User
from routers.auth import router as auth_router
from routers.menu import router as menu_router
from routers.order import router as order_router
from routers.reports import router as reports_router
from models.order_item import OrderItem





app = FastAPI(title="Takeaway Order Management API")
from models.order import Order

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(menu_router)
app.include_router(order_router)
app.include_router(reports_router)




@app.get("/")
def root():
    return {"status": "API running 🚀"}

from fastapi import Depends
from models.user import User
from dependencies import get_current_user

@app.get("/me")
def read_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role
    }

from utils.roles import admin_only

@app.get("/admin-test")
def admin_test(current_user: User = Depends(admin_only)):
    return {"message": "Welcome admin!"}

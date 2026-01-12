# 🍔 Takeaway Order Management System

A full-stack backend system built using **FastAPI** and **SQLAlchemy** for managing a takeaway restaurant.

## 🚀 Features

### 🔐 Authentication & Authorization
- JWT-based login
- Role-based access (Admin / Customer)

### 🍔 Menu Management
- Admin can add and delete menu items
- Customers can view available menu

### 📦 Order Management
- Customers can place orders
- Customers can view their own orders
- Admin can view all orders
- Admin can update order status

## 🛠️ Tech Stack
- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT (python-jose)
- Pydantic

## 📂 Project Structure
# 🍔 Takeaway Order Management System

A full-stack backend system built using **FastAPI** and **SQLAlchemy** for managing a takeaway restaurant.

## 🚀 Features

### 🔐 Authentication & Authorization
- JWT-based login
- Role-based access (Admin / Customer)

### 🍔 Menu Management
- Admin can add and delete menu items
- Customers can view available menu

### 📦 Order Management
- Customers can place orders
- Customers can view their own orders
- Admin can view all orders
- Admin can update order status

## 🛠️ Tech Stack
- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT (python-jose)
- Pydantic

## 📂 Project Structure
backend/
├── models/
├── routers/
├── schemas/
├── utils/
└── main.py

## ▶️ How to Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload


import requests

BASE_URL = "http://127.0.0.1:8000"

def get_headers(token):
    return {
        "Authorization": f"Bearer {token}"
    }

def get_today_sales(token):
    return requests.get(
        f"{BASE_URL}/reports/daily",
        headers=get_headers(token)
    ).json()

def get_weekly_sales(token):
    return requests.get(
        f"{BASE_URL}/reports/weekly",
        headers=get_headers(token)
    ).json()

def get_monthly_sales(token):
    return requests.get(
        f"{BASE_URL}/reports/monthly",
        headers=get_headers(token)
    ).json()

def get_summary(token):
    return requests.get(
        f"{BASE_URL}/reports/summary",
        headers=get_headers(token)
    ).json()

def get_dummy_trend(view):
    if view == "Today":
        return [120, 200, 150, 300, 280, 400, 500]
    elif view == "Weekly":
        return [1200, 1800, 1600, 2200, 2100, 2500, 3000]
    else:
        return [5000, 7000, 6500, 9000, 11000, 13000, 15000]

def get_all_orders(token):
    return requests.get(
        f"{BASE_URL}/orders/all",
        headers=get_headers(token)
    ).json()

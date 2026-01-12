import requests

ADMIN_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoyLCJlbWFpbCI6ImFkbWluQHRlc3QuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzY4MDUyMDQzfQ.Ygrj3kbI3OZcTCFnN3Cln1-VaGNgUR5X3BNokrv0Mfk"

BASE_URL = "http://127.0.0.1:8000"

headers = {
    "Authorization": f"Bearer {ADMIN_TOKEN}"
}

# ----------------------------
# 1. VIEW ALL ORDERS
# ----------------------------
resp = requests.get(f"{BASE_URL}/orders/all", headers=headers)
print("ALL ORDERS STATUS:", resp.status_code)
print("ALL ORDERS RESPONSE:", resp.text)

# ----------------------------
# 2. UPDATE ORDER STATUS
# ----------------------------
order_id = 1          # the order you created earlier
new_status = "preparing"

resp = requests.put(
    f"{BASE_URL}/orders/{order_id}/status",
    params={"status": new_status},
    headers=headers
)

print("UPDATE STATUS CODE:", resp.status_code)
print("UPDATED ORDER:", resp.text)

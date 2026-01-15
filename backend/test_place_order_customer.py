import requests

CUSTOMER_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJlbWFpbCI6InRlamFzd2luX2ZpeGVkQHRlc3QuY29tIiwicm9sZSI6ImN1c3RvbWVyIiwiZXhwIjoxNzY4NDcyMDc3fQ.kD5IfSNezKFwxZXCLhu8fWEivJBlzqOJhaJoZv7cUBI"

url = "http://127.0.0.1:8000/orders/"
headers = {
    "Authorization": f"Bearer {CUSTOMER_TOKEN}",
    "Content-Type": "application/json"
}

# order Veg Burger twice
data = {
    "menu_item_ids": [1,1]
}

response = requests.post(url, json=data, headers=headers)

print("Status:", response.status_code)
print("Response:", response.text)

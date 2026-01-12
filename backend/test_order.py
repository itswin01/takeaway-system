import requests

TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJlbWFpbCI6InRlamFzd2luX2ZpeGVkQHRlc3QuY29tIiwicm9sZSI6ImN1c3RvbWVyIiwiZXhwIjoxNzY4MDUxNjA1fQ.Uq6I3r5x82X_azCKHzIps4lFS4d9jc_AYBrJohVqZpo"

url = "http://127.0.0.1:8000/orders/"
headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

data = {
    "menu_item_ids": [1]
}

response = requests.post(url, json=data, headers=headers)

print("Status:", response.status_code)
print("Response:", response.text)

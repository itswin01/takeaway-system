import requests

TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoyLCJlbWFpbCI6ImFkbWluQHRlc3QuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzY4MDQ4NzgyfQ.bRAdnt1PgUgHE5VTCFQZRN_oBQIQGlr8UjD4CWWCIyY"

url = "http://127.0.0.1:8000/menu/"
headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

data = {
    "name": "Veg Burger",
    "description": "Fresh veggie patty",
    "price": 120,
    "available": True
}

response = requests.post(url, json=data, headers=headers)

print("Status code:", response.status_code)
print("Response:", response.text)

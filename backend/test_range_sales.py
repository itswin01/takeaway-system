import requests

ADMIN_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoyLCJlbWFpbCI6ImFkbWluQHRlc3QuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzY4NDYzNTQzfQ.DmbSkvRkaXJ5GyyNvBRUcuRm6HkHLsWsVPiPj2oqh-I"

url = "http://127.0.0.1:8000/reports/range"
params = {
    "start": "2026-01-01",
    "end": "2026-01-31"
}
headers = {
    "Authorization": f"Bearer {ADMIN_TOKEN}"
}

r = requests.get(url, params=params, headers=headers)
print(r.status_code)
print(r.text)

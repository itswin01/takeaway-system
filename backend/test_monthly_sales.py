import requests

ADMIN_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoyLCJlbWFpbCI6ImFkbWluQHRlc3QuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzY4NDYyMDc5fQ.NIm3WnTS2MKaAmlavwaszu_lyzJ-CEh9aayCN_Bk6GM"

url = "http://127.0.0.1:8000/reports/monthly"
headers = {
    "Authorization": f"Bearer {ADMIN_TOKEN}"
}

r = requests.get(url, headers=headers)
print(r.status_code)
print(r.text)

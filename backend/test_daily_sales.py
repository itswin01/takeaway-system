import requests

ADMIN_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoyLCJlbWFpbCI6ImFkbWluQHRlc3QuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzY4NDYwMDMxfQ.NGDFDOkfYY_Vpj-77ni-dBi77mOIg09szWWrqwb0b-w"

url = "http://127.0.0.1:8000/reports/daily"
headers = {
    "Authorization": f"Bearer {ADMIN_TOKEN}"
}

r = requests.get(url, headers=headers)
print(r.status_code)
print(r.text)

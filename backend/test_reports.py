import requests

ADMIN_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoyLCJlbWFpbCI6ImFkbWluQHRlc3QuY29tIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzY4NDU5NTcyfQ.SJwgeaYXcBvYaQOmH8f8MmtslBbfmIeyfYnSHKU3TwM"

url = "http://127.0.0.1:8000/reports/summary"
headers = {
    "Authorization": f"Bearer {ADMIN_TOKEN}"
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)
print("Response:", response.text)

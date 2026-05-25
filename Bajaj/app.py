import requests
import json
NAME = "Your Full Name"
REG_NO = "YOUR_REG_NUMBER"
EMAIL = "your_email@example.com"
url = (
    "https://jsonplaceholder.typicode.com/posts"
)
payload = {
    "name": "Lishika",
    "regNo": "22BCE1234",
    "email": "lishika@gmail.com"
}
response= requests.post(url,json=payload)
print(response.status_code)
data = response.json()
print(data["name"])
print(data["email"])
print(data["id"])
final_sql_query = """
SELECT *
FROM employees
WHERE salary > 50000;
"""
headers = {
    "Authorization": "Bearer abc123",
    "Content-Type": "application/json"
}
final_payload = {
    "finalQuery": final_sql_query
}
final_response = requests.post(
    url,
    headers=headers,
    json=final_payload
)

final_data = final_response.json()
print(json.dumps(final_data, indent=4))
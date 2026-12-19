import requests
from getpass import getpass

base = "http://127.0.0.1:8000/api/products/"

# 1. Without logging in
print("GET without login:", requests.get(base).status_code)
r = requests.post(base, json={"name": "London", "price": 1200})
print("POST without login:", r.status_code, r.json())

# 2. Get a token with your admin username and password
username = input("Username: ")
password = getpass("Password: ")
r = requests.post("http://127.0.0.1:8000/api/token/",
                  json={"username": username, "password": password})
print("Token request:", r.status_code)
token = r.json()["token"]
headers = {"Authorization": f"Token {token}"}

# 3. With the token
r = requests.get("http://127.0.0.1:8000/api/me/", headers=headers)
print("ME:", r.status_code, r.json())

r = requests.post(base, json={"name": "London", "price": 1200}, headers=headers)
print("POST with token:", r.status_code)
new_id = r.json()["id"]

r = requests.delete(f"{base}{new_id}/", headers=headers)
print("DELETE with token:", r.status_code)

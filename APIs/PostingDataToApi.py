import requests

def authenticate():
    url = "https://api.example.com/auth"
    payload = {"username": "alex", "password": "1234"}
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        print("Authentication Successful")
    else:
        print(f"Authentication Failed: {response.status_code}")

authenticate()

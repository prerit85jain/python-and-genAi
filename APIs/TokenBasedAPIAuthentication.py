import requests

def secure_request():
    token = "abc123"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get("https://api.example.com/hr", headers=headers)
    if response.status_code == 200:
        print("Request Authorized")
    else:
        print("Authorization Failed")

secure_request()

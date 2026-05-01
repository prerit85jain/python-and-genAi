import requests

def safe_request(url):
    try:
        response = requests.get(url, timeout=5)
        return response.text
    except requests.exceptions.Timeout:
        print("Request Timeout: Retrying...")

safe_request("https://api.example.com/payment")

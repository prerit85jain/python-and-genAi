import requests

def fetch_data():
    url = "https://api.example.com/data"
    response = requests.get(url)
    data = response.json()   # parse JSON into dict
    return data

print(fetch_data())

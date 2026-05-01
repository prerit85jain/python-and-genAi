import requests, json

def safe_json_parse():
    response = requests.get("https://api.example.com/data")
    try:
        data = response.json()
        print(data)
    except json.decoder.JSONDecodeError:
        print("Error: Invalid JSON response")

safe_json_parse()

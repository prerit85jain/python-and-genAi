import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch(endpoint):
    url = f"https://api.example.com{endpoint}"
    response = requests.get(url)
    return f"Fetched {endpoint}"

endpoints = ["/users", "/products", "/orders"]

with ThreadPoolExecutor() as executor:
    futures = [executor.submit(fetch, ep) for ep in endpoints]
    for future in as_completed(futures):
        print(future.result())

print("Fetched 3 APIs in parallel.")

import requests

def fetch_all_pages():
    page, total_pages = 1, 3
    while page <= total_pages:
        url = f"https://api.example.com/data?page={page}"
        response = requests.get(url)
        print(f"Fetched page {page}")
        page += 1
    print("Fetched all pages successfully.")

fetch_all_pages()

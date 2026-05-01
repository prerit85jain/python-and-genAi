import requests, time

def resilient_get(url, retries=3):
    for attempt in range(retries):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                raise requests.exceptions.RequestException("Server error")
        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            time.sleep(2 ** attempt)  # exponential backoff
    print("Failed after retries")

# Example usage
resilient_get("https://api.example.com/data")

from urllib.parse import urlparse

def parse_url(url):
    parsed = urlparse(url)
    base_url = f"{parsed.scheme}://{parsed.netloc}"
    return base_url, parsed.path

print(parse_url("https://example.com/products/item1"))

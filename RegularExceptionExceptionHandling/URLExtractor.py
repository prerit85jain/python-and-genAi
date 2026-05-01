import re

def extract_urls(text):
    pattern = r'https?://\S+'
    return re.findall(pattern, text)

text = "Visit https://google.com and http://github.com"
print(extract_urls(text))

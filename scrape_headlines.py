import requests
from bs4 import BeautifulSoup

# URL of the news site
url = 'https://www.reuters.com/'

# Send HTTP GET request
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

# Extract top headlines (typically h2 or h3 tags)
headlines = []
for tag in soup.find_all(['h2', 'h3'], limit=20):
    text = tag.get_text(strip=True)
    if text and len(text.split()) > 3:
        headlines.append(text)

# Save to a text file
with open("top_headlines.txt", "w", encoding="utf-8") as f:
    for line in headlines:
        f.write(line + "\n")

print("Headlines saved to top_headlines.txt")

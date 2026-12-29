import requests
from bs4 import BeautifulSoup

# BBC News website
url = "https://www.bbc.com/news"

# Browser-like request headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Fetch website HTML
response = requests.get(
    url,
    headers=headers,
    timeout=15
)

# Check response
response.raise_for_status()

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find headlines
headlines = soup.select(
    'h2[data-testid="card-headline"]'
)

# Print top 5 headlines
print("\n===== BBC TOP 5 NEWS HEADLINES =====\n")

count = 0

for headline in headlines:
    text = headline.get_text(strip=True)

    if text:
        count += 1
        print(f"{count}. {text}")

    if count == 5:
        break

if count == 0:
    print("No headlines found. Check the HTML selector.")
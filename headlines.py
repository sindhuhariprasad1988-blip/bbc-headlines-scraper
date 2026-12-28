import sys

import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
WANTED = 5

# 1. Fetch the page
page = requests.get(URL, headers=HEADERS, timeout=10)

# 2. Check the status code before parsing
if page.status_code != 200:
    print(f"Could not load the page. Status code: {page.status_code}")
    sys.exit(1)

# 3. Parse the HTML
soup = BeautifulSoup(page.text, "html.parser")

# 4. Find headlines: h2 tags whose class contains "CardHeadline"
#    (found by Inspect in Chrome; the random part of the class can change, so we match only the stable word)
items = soup.select("h2[class*=CardHeadline]")

# 5. Clean: strip spaces, skip empty and duplicate headlines
headlines = []
for item in items:
    text = item.get_text(" ", strip=True)
    if text and text not in headlines:
        headlines.append(text)
    if len(headlines) == WANTED:
        break

# 6. Handle fewer than 5
if not headlines:
    print("No headlines found. The page may load them with JavaScript.")
    sys.exit(1)
if len(headlines) < WANTED:
    print(f"Only {len(headlines)} headlines found.")

# 7. Print numbered 1 to 5
for i, headline in enumerate(headlines, 1):
    print(f"{i}. {headline}")

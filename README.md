# Top 5 BBC News Headlines (Week 3 Day 5)

A small Python script that opens [bbc.com/news](https://www.bbc.com/news) and prints the top 5 headlines in the terminal.

**Tools:** Python, requests, BeautifulSoup

## How I found the headline tag
1. Opened bbc.com/news in Chrome, used **Inspect** (Ctrl + Shift + C) on the first headline.
2. The headline is an `h2` with class `IndexCardHeading-styles__CardHeadlineStyled-sc-...`.
3. The end of that class (`sc-c7d910a6-3 GrFgy`) is auto-generated and can change, so I match only the stable word: `h2[class*=CardHeadline]`.
4. Tested in the browser Console first: `$$('h2[class*=CardHeadline]').length` returned 45 (headline cards only, not the whole page).

## What the script does
- Sends a normal browser User-Agent (some sites block the default Python one)
- Checks the status code before parsing
- Strips whitespace, skips empty and duplicate headlines
- Prints exactly 5, numbered 1 to 5
- Handles fewer than 5 without crashing (prints a message instead)

## Run it
```
python -m venv venv
venv\Scripts\Activate.ps1      # Windows
pip install requests beautifulsoup4
python headlines.py
```

## Output
![Terminal output](screenshots/terminal-output.png)

## If a site loads headlines with JavaScript
requests only gets the first HTML, so it would find nothing. Then I would use a real browser tool such as Playwright or Selenium, or check the Network tab for the JSON the page loads.

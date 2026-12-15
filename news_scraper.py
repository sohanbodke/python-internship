"""
News Headlines Scraper
----------------------
Fetches a public news webpage, extracts headline text from h2/h3 tags,
and saves the results to headlines.txt.

Install dependencies:
    python -m pip install requests beautifulsoup4

Run:
    python news_scraper.py
"""

from pathlib import Path

import requests
from bs4 import BeautifulSoup

# You can replace this URL with another public news homepage.
NEWS_URL = "https://www.bbc.com/news"
OUTPUT_FILE = Path(__file__).with_name("headlines.txt")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


def fetch_html(url: str) -> str:
    """Download the webpage HTML and return it as text."""
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()
    return response.text


def extract_headlines(html: str) -> list[str]:
    """Extract unique, non-empty headlines from h2 and h3 tags."""
    soup = BeautifulSoup(html, "html.parser")
    headlines = []
    seen = set()

    for tag in soup.find_all(["h2", "h3"]):
        headline = tag.get_text(" ", strip=True)
        headline = " ".join(headline.split())

        if headline and headline not in seen:
            seen.add(headline)
            headlines.append(headline)

    return headlines


def save_headlines(headlines: list[str], output_file: Path) -> None:
    """Write the extracted headlines to a UTF-8 text file."""
    with output_file.open("w", encoding="utf-8") as file:
        file.write("NEWS HEADLINES\n")
        file.write("=" * 60 + "\n\n")

        if not headlines:
            file.write("No headlines were found. The website layout may have changed.\n")
            return

        for number, headline in enumerate(headlines, start=1):
            file.write(f"{number}. {headline}\n")


def main() -> None:
    print(f"Fetching news from: {NEWS_URL}")

    try:
        html = fetch_html(NEWS_URL)
        headlines = extract_headlines(html)
        save_headlines(headlines, OUTPUT_FILE)

        print(f"Successfully extracted {len(headlines)} headline(s).")
        print(f"Saved results to: {OUTPUT_FILE}")

        for number, headline in enumerate(headlines[:10], start=1):
            print(f"{number}. {headline}")

    except requests.exceptions.Timeout:
        print("Error: The website took too long to respond.")
    except requests.exceptions.HTTPError as error:
        print(f"HTTP error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Network error: {error}")
    except OSError as error:
        print(f"File error: {error}")


if __name__ == "__main__":
    main()

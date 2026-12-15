# News Headlines Scraper

A simple Python web-scraping project that fetches a public news webpage, extracts headline text from HTML heading tags (`<h2>` and `<h3>`), and saves the results to a text file.

## Features

- Sends an HTTP GET request using `requests`.
- Parses webpage HTML using `BeautifulSoup`.
- Extracts non-empty, unique headlines from `<h2>` and `<h3>` tags.
- Saves the headlines in `headlines.txt`.
- Handles common network, HTTP, timeout, and file errors.

## Technologies Used

- Python 3
- Requests
- BeautifulSoup4

## Project Structure

```text
News-Headlines-Scraper/
├── news_scraper.py
├── requirements.txt
├── README.md
├── .gitignore
└── headlines.txt       # Generated when the script runs
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd News-Headlines-Scraper
```

If you have not uploaded the project to GitHub yet, simply open the project folder in your terminal.

### 2. Create a virtual environment

On macOS or Linux:

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

```bash
source venv/bin/activate
```

When it is active, your terminal prompt should show `(venv)`.

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

If you have not created `requirements.txt`, its contents should be:

```text
requests
beautifulsoup4
```

## How to Run

Run the following command from the project folder while the virtual environment is active:

```bash
python news_scraper.py
```

The script fetches the configured news webpage, extracts available headlines, and creates or overwrites `headlines.txt` in the same folder.

## Example Output

Terminal output will look similar to this (the headlines will vary):

```text
Fetching news from: https://www.bbc.com/news
Successfully extracted 10 headline(s).
Saved results to: /path/to/News-Headlines-Scraper/headlines.txt

1. Example news headline
2. Another example news headline
```

The generated `headlines.txt` file contains a numbered list of extracted headlines.

## Configuration

The default webpage is configured in `news_scraper.py`:

```python
NEWS_URL = "https://www.bbc.com/news"
```

You can change this value to another publicly accessible news webpage. The scraper looks for `<h2>` and `<h3>` elements, so the selected website must use those tags for its headlines. Website layouts can change, and some websites may block automated requests or render content with JavaScript.

## Important Notes

- Use the scraper only on publicly accessible pages and respect the website's Terms of Service, robots.txt rules, and rate limits.
- Do not send frequent requests. This script makes one request each time it runs.
- The scraper is for learning and educational purposes.
- Extracted headlines may include headings that are not news stories, depending on the website's HTML structure.

## Troubleshooting

**Externally managed environment / PEP 668 error**

Do not install packages into Homebrew's system-managed Python. Create and activate the virtual environment using the commands above, then install packages inside it.

**No headlines found**

The website may have changed its HTML structure or may use JavaScript to load headlines. Check the page's HTML and update the extraction logic if necessary.

**HTTP or network error**

Check your internet connection and confirm that the webpage is accessible. The website may temporarily block requests or return an HTTP error.

## Deactivate the Virtual Environment

When you finish working on the project:

```bash
deactivate
```

## Author

Sohan Bodke

## License

This project is intended for educational use. Check the target website's terms before collecting or reusing its content.

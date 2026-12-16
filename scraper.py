
# =====================================================
# CODEALPHA INTERNSHIP
# TASK 1: WEB SCRAPING USING PYTHON
# =====================================================

import requests
from bs4 import BeautifulSoup
import pandas as pd
from pathlib import Path
from urllib.parse import urljoin
import time

# STEP 1: PROJECT SETTINGS

BASE_URL = "https://quotes.toscrape.com/"

PROJECT_FOLDER = Path(__file__).resolve().parent

DATA_FOLDER = PROJECT_FOLDER / "data"
DATA_FOLDER.mkdir(exist_ok=True)

OUTPUT_FILE = DATA_FOLDER / "quotes.csv"

# STEP 2: CONNECT TO WEBSITE

headers = {
    "User-Agent": "Mozilla/5.0 (compatible; CodeAlphaLearningProject/1.0)"
}

session = requests.Session()
session.headers.update(headers)

all_quotes = []

current_url = BASE_URL
page_number = 1

print("====================================")
print(" CODEALPHA - WEB SCRAPING PROJECT")
print("====================================")

try:

    # STEP 3: SCRAPE ALL WEBSITE PAGES

    while current_url:

        print(f"\nScraping Page {page_number}...")

        response = session.get(current_url, timeout=20)
        response.raise_for_status()

        print("Website Status:", response.status_code)

        soup = BeautifulSoup(response.text, "html.parser")

        quote_blocks = soup.find_all("div", class_="quote")

        if not quote_blocks:
            print("No quotes found on this page.")
            break

        # STEP 4: EXTRACT DATA

        for quote_block in quote_blocks:

            quote_element = quote_block.find(
                "span", class_="text"
            )

            author_element = quote_block.find(
                "small", class_="author"
            )

            tag_elements = quote_block.find_all(
                "a", class_="tag"
            )

            quote_text = (
                quote_element.get_text(strip=True)
                if quote_element else ""
            )

            author_name = (
                author_element.get_text(strip=True)
                if author_element else ""
            )

            tags = [
                tag.get_text(strip=True)
                for tag in tag_elements
            ]

            all_quotes.append({
                "Quote": quote_text,
                "Author": author_name,
                "Tags": ", ".join(tags)
            })

        print("Quotes collected:", len(quote_blocks))

        # STEP 5: FIND NEXT PAGE

        next_button = soup.select_one("li.next a")

        if next_button:

            next_page = next_button.get("href")

            current_url = urljoin(current_url, next_page)

            page_number += 1

            time.sleep(1)

        else:

            current_url = None

    # STEP 6: CREATE DATAFRAME

    if not all_quotes:
        print("\nNo data was collected.")
        raise SystemExit(1)

    df = pd.DataFrame(all_quotes)

    # STEP 7: ARRANGE COLUMNS IN REQUIRED ORDER

    df = df[["Author", "Quote", "Tags"]]

    # Remove empty quotes
    df = df[df["Quote"].str.strip() != ""]

    # STEP 8: SAVE DATA INTO CSV FILE

    df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    # STEP 9: DISPLAY FINAL RESULTS

    print("\n====================================")
    print(" SCRAPING COMPLETED SUCCESSFULLY!")
    print("====================================")

    print("\nTotal pages scraped:", page_number)
    print("Total quotes collected:", len(df))

    print("\nFirst 5 records:")
    print(df.head())

    print("\nFinal column order:")
    print(list(df.columns))

    print("\nCSV file saved at:")
    print(OUTPUT_FILE)

except requests.exceptions.RequestException as error:

    print("\nWebsite connection error:")
    print(error)

except Exception as error:

    print("\nAn unexpected error occurred:")
    print(error)

finally:

    session.close()

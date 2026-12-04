
import requests
import pandas as pd

from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin
from datetime import datetime


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CSV_FILE = DATA_DIR / "books.csv"

DATA_DIR.mkdir(exist_ok=True)


# Website configuration
BASE_URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "PricePulse/1.0 (Educational Web Scraping Project)"
}

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


def scrape_books():

    all_books = []
    current_url = BASE_URL
    page_number = 1

    session = requests.Session()
    session.headers.update(HEADERS)

    print("PricePulse Scraper Started...\n")

    while current_url:

        try:
            print(f"Scraping Page {page_number}...")

            response = session.get(current_url, timeout=15)
            response.raise_for_status()

            response.encoding = response.apparent_encoding

            soup = BeautifulSoup(response.text, "html.parser")

            books = soup.find_all(
                "article",
                class_="product_pod"
            )

            if not books:
                print("No products found on this page.")
                break

            for book in books:

                name = book.h3.a["title"]

                price_text = book.find(
                    "p",
                    class_="price_color"
                ).text.strip()

                price = float(
                    price_text.replace("£", "").replace("Â", "")
                )

                rating_class = book.p["class"][1]
                rating = RATING_MAP.get(rating_class, 0)

                availability = book.find(
                    "p",
                    class_="instock availability"
                ).text.strip()

                product_url = urljoin(
                    current_url,
                    book.h3.a["href"]
                )

                all_books.append({
                    "Product Name": name,
                    "Price (£)": price,
                    "Rating": rating,
                    "Availability": availability,
                    "Product URL": product_url,
                    "Scraped At": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                })

            # Find next page
            next_button = soup.find("li", class_="next")

            if next_button:
                next_link = next_button.a["href"]
                current_url = urljoin(current_url, next_link)
                page_number += 1
            else:
                current_url = None

        except requests.exceptions.RequestException as error:
            print(f"Network error: {error}")
            break

        except (AttributeError, KeyError, IndexError, ValueError) as error:
            print(f"Data extraction error: {error}")
            break

    session.close()

    return all_books


def save_data(books):

    if not books:
        print("\nNo data available to save.")
        return

    df = pd.DataFrame(books)

    df.to_csv(
        CSV_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nScraping Completed Successfully!")
    print(f"Total Products Scraped: {len(df)}")
    print(f"Data saved at: {CSV_FILE}")

    print("\nSample Data:")
    print(df.head())


if __name__ == "__main__":

    books_data = scrape_books()
    save_data(books_data)

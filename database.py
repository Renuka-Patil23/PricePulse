
import sqlite3
import pandas as pd

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

CSV_FILE = DATA_DIR / "books.csv"
DB_FILE = DATA_DIR / "pricepulse.db"


def create_database():

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            current_price REAL NOT NULL,
            rating INTEGER,
            availability TEXT,
            product_url TEXT UNIQUE,
            last_scraped_at TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS price_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            price REAL NOT NULL,
            scraped_at TEXT NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)

    connection.commit()
    connection.close()

    print("Database and tables created successfully!")


def save_products():

    if not CSV_FILE.exists():
        print("CSV file not found. Run the scraper first.")
        return

    df = pd.read_csv(CSV_FILE)

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    try:
        for _, row in df.iterrows():

            cursor.execute("""
                INSERT INTO products (
                    product_name,
                    current_price,
                    rating,
                    availability,
                    product_url,
                    last_scraped_at
                )
                VALUES (?, ?, ?, ?, ?, ?)

                ON CONFLICT(product_url) DO UPDATE SET
                    product_name = excluded.product_name,
                    current_price = excluded.current_price,
                    rating = excluded.rating,
                    availability = excluded.availability,
                    last_scraped_at = excluded.last_scraped_at
            """, (
                row["Product Name"],
                row["Price (£)"],
                row["Rating"],
                row["Availability"],
                row["Product URL"],
                row["Scraped At"]
            ))

            cursor.execute("""
                SELECT id FROM products
                WHERE product_url = ?
            """, (row["Product URL"],))

            product_id = cursor.fetchone()[0]

            cursor.execute("""
                INSERT INTO price_history (
                    product_id,
                    price,
                    scraped_at
                )
                VALUES (?, ?, ?)
            """, (
                product_id,
                row["Price (£)"],
                row["Scraped At"]
            ))

        connection.commit()
        print(f"Successfully saved {len(df)} products to database!")

    except sqlite3.Error as error:
        connection.rollback()
        print(f"Database error: {error}")

    finally:
        connection.close()


if __name__ == "__main__":

    create_database()
    save_products()

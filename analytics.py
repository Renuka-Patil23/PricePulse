
import sqlite3
import pandas as pd

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "data" / "pricepulse.db"


def get_connection():
    return sqlite3.connect(DB_FILE)


def get_product_data():

    connection = get_connection()

    query = """
        SELECT
            id,
            product_name,
            current_price,
            rating,
            availability,
            product_url,
            last_scraped_at
        FROM products
    """

    df = pd.read_sql_query(query, connection)
    connection.close()

    return df


def get_price_history():

    connection = get_connection()

    query = """
        SELECT
            p.product_name,
            h.price,
            h.scraped_at
        FROM price_history h
        JOIN products p
        ON h.product_id = p.id
        ORDER BY h.scraped_at
    """

    df = pd.read_sql_query(query, connection)
    connection.close()

    return df


def get_summary():

    df = get_product_data()

    if df.empty:
        return {
            "total_products": 0,
            "average_price": 0,
            "lowest_price": 0,
            "highest_price": 0,
            "average_rating": 0
        }

    return {
        "total_products": len(df),
        "average_price": round(df["current_price"].mean(), 2),
        "lowest_price": round(df["current_price"].min(), 2),
        "highest_price": round(df["current_price"].max(), 2),
        "average_rating": round(df["rating"].mean(), 2)
    }


if __name__ == "__main__":

    summary = get_summary()

    print("\n========== PRICEPULSE ANALYTICS ==========")

    for key, value in summary.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    print("\nTop 5 Cheapest Products:")

    df = get_product_data()

    print(
        df.sort_values("current_price")[
            ["product_name", "current_price"]
        ].head()
    )

    print("\nPrice History Records:", len(get_price_history()))

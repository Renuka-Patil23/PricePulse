import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

book_data = []

for book in books:
    name = book.h3.a["title"]
    price = book.find("p", class_="price_color").text

    book_data.append({
        "Book Name": name,
        "Price": price
    })

df = pd.DataFrame(book_data)

df.to_csv("data/books.csv", index=False, encoding="utf-8-sig")

print("Data successfully saved to CSV!")
print(df.head())
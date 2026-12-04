# 📊 PricePulse – Smart Product Intelligence System

PricePulse is a Python-based web scraping and product analytics system that collects product information, stores pricing data, and presents useful insights through an interactive dashboard.

It helps users explore product prices, compare products, analyze price distributions, and track historical price records.

## 🚀 Features

- **Automated Web Scraping:** Collects product information using Requests and BeautifulSoup.
- **Product Database:** Stores product details using SQLite.
- **Price History Tracking:** Maintains historical price snapshots.
- **Interactive Dashboard:** Displays insights using Streamlit.
- **Product Explorer:** Search products and filter them by price.
- **Price Analytics:** View average, minimum, and maximum prices.
- **Price Change Indicator:** Identify price increases, decreases, and unchanged prices.
- **Data Visualization:** Interactive charts using Plotly.

## 🛠️ Technologies Used

| Technology    | Purpose                    |
| ------------- | -------------------------- |
| Python        | Core programming           |
| Requests      | Fetch web pages            |
| BeautifulSoup | HTML parsing               |
| Pandas        | Data processing            |
| SQLite        | Database management        |
| Streamlit     | Dashboard development      |
| Plotly        | Interactive visualizations |

## 📁 Project Structure

```text
PricePulse/
│
├── scraper/
│   └── scraper.py
│
├── data/
│   ├── books.csv
│   └── pricepulse.db
│
├── app.py
├── database.py
├── analytics.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/Renuka-Patil23/PricePulse.git
cd PricePulse
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the virtual environment**

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the web scraper**

```bash
python scraper/scraper.py
```

**6. Update the database**

```bash
python database.py
```

**7. Launch the dashboard**

```bash
streamlit run app.py
```

## 📊 Dashboard Sections

- **Overview:** Product statistics, price distribution, and rating analysis.
- **Products:** Search, explore, and filter products.
- **Price History:** View historical prices and price change indicators.

## 🖥️ Dashboard Preview

### 1. Overview Dashboard

![PricePulse Overview](screenshots/overview.png)

![PricePulse Overview - More Analytics](screenshots/overview-bottom.png)

### 2. Product Explorer

![PricePulse Products](screenshots/products.png)

### 3. Price History

![PricePulse Price History](screenshots/price-history.png)

![PricePulse Price History - More Analytics](screenshots/price-history-1.png)

## 🌐 Data Source

This project uses [Books to Scrape](https://books.toscrape.com/), a demo website created for web scraping practice and learning purposes.

## 🎯 Project Objective

The main objective of PricePulse is to demonstrate practical skills in web scraping, data processing, database management, data analytics, and interactive dashboard development using Python.

## 👩‍💻 Author

**Renuka Patil**

GitHub: [Renuka-Patil23](https://github.com/Renuka-Patil23)

---

*Built with Python | PricePulse – Smart Product Intelligence System*

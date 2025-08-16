import pandas as pd
import re
from datetime import datetime
from scraper import scrape_flipkart_price, scrape_amazon_price, scrape_croma_price

def clean_price(price_str):
    """Convert '₹69,999' → 69999"""
    if not price_str:
        return None
    return int(re.sub(r"[^\d]", "", price_str))

def collect_prices(product_name, flipkart_url=None, amazon_url=None, croma_url=None):
    """Fetch prices from all platforms"""
    data = []

    if flipkart_url:
        fk_price = scrape_flipkart_price(flipkart_url)
        if fk_price:
            data.append({"Platform": "Flipkart", "Product": product_name, "Price": clean_price(fk_price)})

    if amazon_url:
        am_price = scrape_amazon_price(amazon_url)
        if am_price:
            data.append({"Platform": "Amazon", "Product": product_name, "Price": clean_price(am_price)})

    if croma_url:
        cr_price = scrape_croma_price(croma_url)
        if cr_price:
            data.append({"Platform": "Croma", "Product": product_name, "Price": clean_price(cr_price)})

    df = pd.DataFrame(data)
    return df


def save_prices(df, filename="prices.csv"):
    """Save current prices to CSV with timestamp"""
    df = df.copy()
    df["Timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        old = pd.read_csv(filename)
        df = pd.concat([old, df], ignore_index=True)
    except FileNotFoundError:
        pass

    df.to_csv(filename, index=False)


def load_history(filename="prices.csv"):
    """Load historical price data if available"""
    try:
        return pd.read_csv(filename)
    except FileNotFoundError:
        return pd.DataFrame()

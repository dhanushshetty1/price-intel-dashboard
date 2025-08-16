import requests
import time
from bs4 import BeautifulSoup

# 🔑 Replace with your ScraperAPI key
API_KEY = "ca27d6644d7cc0dc05579f67125249e0"
BASE_URL = "https://api.scraperapi.com"

def get_page(url, retries=2):
    """Fetch page content using ScraperAPI with retries"""
    for i in range(retries):
        try:
            payload = {"api_key": API_KEY, "url": url, "render": "false"}  # render=false = faster
            res = requests.get(BASE_URL, params=payload, timeout=20)
            if res.status_code == 200:
                return res.text
            else:
                print(f"⚠️ Attempt {i+1}: status {res.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"⚠️ Attempt {i+1} failed: {e}")
            time.sleep(2)
    return None


# ---------------------- SCRAPERS ----------------------

def scrape_amazon_price(url):
    """Scrape price from Amazon using ScraperAPI"""
    html = get_page(url)
    if not html:
        print("❌ Failed to fetch Amazon page")
        return None

    soup = BeautifulSoup(html, "html.parser")
    selectors = ["a-price-whole", "a-offscreen"]
    for sel in selectors:
        price = soup.find("span", {"class": sel})
        if price:
            return price.get_text(strip=True)

    print("⚠️ Amazon selector failed. Check HTML manually.")
    return None


def scrape_croma_price(url):
    """Scrape price directly from Croma (no ScraperAPI needed)"""
    try:
        res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
        if res.status_code != 200:
            return None
        soup = BeautifulSoup(res.text, "html.parser")
        price = soup.find("span", {"class": "amount"})
        return price.get_text(strip=True) if price else None
    except Exception as e:
        print(f"❌ Croma scrape failed: {e}")
        return None


def scrape_flipkart_price(url):
    """Fallback for Flipkart (dummy value)"""
    print("⚠️ Flipkart scraping skipped (using fallback value).")
    return "₹67,499"

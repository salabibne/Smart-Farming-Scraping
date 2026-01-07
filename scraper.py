from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import CHROME_HEADLESS, SCRAPE_SOURCE
import time

def scrape_products(product_list):
    options = Options()
    if CHROME_HEADLESS:
        options.add_argument("--headless")
    
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)
    
    all_results = []

    try:
        for product_name in product_list:
            driver.get(SCRAPE_SOURCE) # e.g., https://chaldal.com/
            
            # 1. Search for the product
            search_box = wait.until(EC.element_to_be_clickable((By.NAME, "mainSearch")))
            search_box.clear()
            search_box.send_keys(product_name)
            time.sleep(2) # Give it a moment to filter results

            # 2. Extract elements
            # We use presence_of_all to find the main containers or specific attributes
            names = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".product .name"))
    )
            weights = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".product .subText"))
    )
            prices = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".price span:last-child"))
    )

            # 3. Zip and Clean data
            for n, w, p in zip(names, weights, prices):
                print("name", n.text)
                print("weight", w.text)
                print("price", p.text)
                try:
                    # Clean the price (Remove Taka sign, commas, and handle empty)
                   
                    
                    all_results.append({
                        "name": n.text,
                        "category": product_name, # Keeps track if it was from 'rice' or 'lentil' search
                        "weight": w.text,
                        "price": p.text,
                        "source": SCRAPE_SOURCE,
                        "scraped_at": time.strftime('%Y-%m-%d %H:%M:%S')
                    })
                except Exception as e:
                    print(f"Error parsing item: {e}")
                    continue
                    
    finally:
        driver.quit()
    
    return all_results
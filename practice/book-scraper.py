import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import pandas as pd
import os
options = Options()
options.add_argument("--headless")

driver = webdriver.Chrome(options=options)
driver.get("https://books.toscrape.com/")

WebDriverWait(driver,10).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".product_pod"))
)

results = []

category_list = driver.find_element(By.CSS_SELECTOR, ".nav-list")
categories = category_list.find_elements(By.TAG_NAME, "li")
category_data = [(category.find_element(By.TAG_NAME, "a").text.strip(),
                category.find_element(By.TAG_NAME, "a").get_attribute("href").strip()) \
                  for category in categories]

def get_page_data(books, category):
    for book in books:
        title = book.find_element(By.TAG_NAME, "h3").find_element(By.TAG_NAME, "a").get_attribute("title")
        price = book.find_element(By.CSS_SELECTOR, ".price_color").text.strip()
        rating = book.find_element(By.CSS_SELECTOR, ".star-rating").get_attribute("class")[11:].strip()
        results.append(
            {
                "category": category,
                "title": title,
                "rating":rating,
                "price": price
                
            }
        )

for data in category_data:
    category_title, link = data
    driver.get(link)
    books = driver.find_elements(By.CSS_SELECTOR, ".product_pod")
    get_page_data(books, category_title)

os.makedirs("data", exist_ok=True)
df = pd.DataFrame(results)
df.to_csv("data/books.csv")
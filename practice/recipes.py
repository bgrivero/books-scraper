import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException
# options = Options()
# options.add_argument("--headless")

driver = webdriver.Chrome()
driver.get("https://www.allrecipes.com/search?q=chicken")

wait = WebDriverWait(driver,10)

try:
    accept_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))
    )
    accept_btn.click()
except TimeoutException:
    print("No cookie banner found — continuing...")

time.sleep(1)

for i in range(2):
    next_btn = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "li.mntl-pagination__next a"))
    )
    driver.execute_script("arguments[0].scrollIntoView({block:'center'})",next_btn)
    driver.execute_script("arguments[0].click()", next_btn)
    time.sleep(2)

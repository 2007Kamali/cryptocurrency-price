import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import pandas as pd

options = Options()
options.add_argument("--remote-allow-origins=*")
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

try:
    print("Opening CoinMarketCap...")
    driver.get("https://coinmarketcap.com/")
    
    # Wait for table to actually load
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.XPATH, '//table/tbody/tr'))
    )
    time.sleep(3)
    
    rows = driver.find_elements(By.XPATH, '//table/tbody/tr')
    print(f"Total rows found: {len(rows)}\n")
    
    data = []
    for row in rows[:10]: # Top 10 coins
        cols = row.find_elements(By.TAG_NAME, 'td')
        if len(cols) > 7:
            rank = cols[1].text
            name = cols[2].find_element(By.TAG_NAME, 'p').text
            price = cols[3].text
            change_24h = cols[4].text.split('\n')[0]
            market_cap = cols[7].text
            
            print(f"{rank}. {name} | {price} | {change_24h} | {market_cap}")
            data.append([name, price, change_24h, market_cap])
    
    # Creates the CSV your project doc asks for
    df = pd.DataFrame(data, columns=['Name', 'Price', '24h %', 'Market Cap'])
    df.to_csv('crypto_prices.csv', index=False)
    print("\nCSV file created: crypto_prices.csv")

except Exception as e:
    print(f"Error happened: {e}")

finally:
    input("Press Enter to close the browser...")
    driver.quit()
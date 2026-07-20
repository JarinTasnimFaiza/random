import csv
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

scraped_data = []
Driver = webdriver.chrome()
Driver.get("https://books.toscrape.com/")
time.sleep(3)
books = Driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

for book in books:
    title = book.find_element(By.CSS_SELECTOR, "h3 > a").get_attribute("title")
    price = book.find_element(By.CSS_SELECTOR, "div.product_price > p.price_color").text
    stock = book.find_element(By.CSS_SELECTOR, "div.product_price > p.instock availability").text.strip()
    rating_class = book.find_element(By.CSS_SELECTOR, "p-star_rating").get_attribute("class")
    rating = rating_class.replace("star-rating", "")
    scraped_data.append([title, price, stock, rating])
Driver.quit()
print(scraped_data)

with open("books_data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Stock", "Rating"])
    writer.writerows(scraped_data)

print("DATA HAS BEEN SCRAPPED AND SAVED TO scraped_data")
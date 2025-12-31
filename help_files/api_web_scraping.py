#  for web scraping purposes to pull the data out of HTML and XML files.
from bs4 import BeautifulSoup
import requests

URL = "http://www.example.com"
page = requests.get(URL)
soup = BeautifulSoup(page.content, "html.parser")

# Example Scrapy Spider for scraping quotes
# to extract the data from the website.
import scrapy
class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = ['http://quotes.toscrape.com/tag/humor/',]
    def parse(self, response):
        for quote in response.css('div.quote'):
            yield {'quote': quote.css('span.text::text').get()}

# selenium is used to automate web browsers for web scraping.
from selenium import webdriver
#driver = webdriver.Firefox()
#driver.get("https://en.wikipedia.org/")


import pandas as pd
# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#                   "AppleWebKit/537.36 (KHTML, like Gecko) "
#                   "Chrome/120.0 Safari/537.36"
# }

URL = 'https://en.wikipedia.org/wiki/List_of_largest_banks'
#response = requests.get(URL, headers=headers)
#response.raise_for_status()  # raises error if request failed
tables = pd.read_html(URL)
df = tables[0]
print(df)

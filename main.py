
from src.tools.tools import web_search, scrape_url

result = web_search.invoke("Latest news on the stock market")
print(result)

result = scrape_url.invoke("https://www.google.com")
print(result)

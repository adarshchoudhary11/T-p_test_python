# Q11. Web Scraping Task: (5 Marks) 
# • Scrape this website: http://quotes.toscrape.com 
# • Get all quotes and authors • Print only quotes by 'Albert Einstein' 
# • Save ALL quotes to 'quotes.json' 
# • Print total number of quotes scraped


# Q11. Web Scraping Task

import requests
from bs4 import BeautifulSoup
import json

try:
    url = "http://quotes.toscrape.com"
    response = requests.get(url)

    if response.status_code == 200:

        soup = BeautifulSoup(response.text, "html.parser")

        quotes_data = []

     
        quotes = soup.find_all("div", class_="quote")

        print("Albert Einstein Quotes:")
        print("-" * 50)

        for q in quotes:
            quote_text = q.find("span", class_="text").get_text()
            author = q.find("small", class_="author").get_text()

            quotes_data.append({
                "quote": quote_text,
                "author": author
            })

            
            if author == "Albert Einstein":
                print(quote_text)

  
        with open("quotes.json", "w", encoding="utf-8") as file:
            json.dump(quotes_data, file, indent=4, ensure_ascii=False)

        print("\nAll quotes saved to quotes.json")

        
        print("Total number of quotes scraped:", len(quotes_data))

    else:
        print("Failed to access website.")
        print("Status Code:", response.status_code)

except requests.exceptions.RequestException as e:
    print("Request Error:", e)

except Exception as e:
    print("Error:", e)
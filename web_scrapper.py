import requests
from bs4 import BeautifulSoup

def scrape_articles(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text,'html.parser')

        articles = soup.find_all('a',class_ = 'article-title')

        for article in articles:
            title = article.get_text(strip=True)
            link = article['href']
            print(f"Title: {title}\nLink: {link}\n")
    
    except requests.exceptions.RequestException as e:
        print(f"An error occured:{e}")

url = input("Enter the url of the website to scrape:")
scrape_articles(url)

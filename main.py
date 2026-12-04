
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

while url:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Знаходимо всі книги на сторінці
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        # Назва книги
        name = book.h3.a["title"]

        # Ціна книги
        price = book.find("p", class_="price_color").text

        print("Назва:", name)
        print("Ціна:", price)
        print("-" * 30)

    # Перехід на наступну сторінку
    next_page = soup.find("li", class_="next")

    if next_page:
        next_url = next_page.a["href"]
        url = requests.compat.urljoin(url, next_url)
    else:
        url = None

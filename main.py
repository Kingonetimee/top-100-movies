import requests as r
from bs4 import BeautifulSoup


URL = "https://www.afi.com/afis-100-years-100-movies/"
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

response = r.get(url=URL, headers= headers)
content = response.text



soup = BeautifulSoup(content, "html.parser")

movie = soup.find_all(name="h6", class_ = "q_title")

texts = [name.getText() for name in movie]
with open("movie.txt", "w") as file:
    for title in texts:
        file.write(f"{title}\n")


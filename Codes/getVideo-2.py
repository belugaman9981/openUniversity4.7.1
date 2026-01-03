import requests as req
from bs4 import BeautifulSoup as bs4

serverUrl = "https://kaka.china-mt.org/"


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    
}

url  = "https://kaka.china-mt.org/anime/54628/"
html = req.get(url, headers=headers).text
print(html)

soup = bs4(html, 'html.parser')

movUrls = soup.find('div', class_='movurl').find_all('a')

movUrl = []

for u in movUrls:
    movUrl.append(u.get("href"))

for index, item in enumerate(movUrl):
    movUrl[index] = serverUrl + item
    print(serverUrl + item)
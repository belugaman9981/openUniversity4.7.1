import requests as req, re
from bs4 import BeautifulSoup as bs4
from selenium import webdriver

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
    
    
videos = []
title  = []

chrome_driver = '../driver/chromedriver.exe'

for u in movUrl:
    driver = webdriver.Chrome()
    driver.implicitly_wait(15)
    
    driver.get(u)


    soup  = bs4(html, 'html.parser')
    video = soup.find('title').string.split('-')[0]
    
    driver.switch_to.frame('playframe')
    html  = webdriver.page_source
    
    soup  = bs4(html, 'html.parser')
    tname = soup.find('title').string.split(' ')[0]
    thtml = re.findall(r'(http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(),]|(?:%[0-9a-fA-F]))+\.mp4', html)
    tname = video + thtml
    
    title.append(tname)
    videos.append(thtml)
    
    webdriver.quit()

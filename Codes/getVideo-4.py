import requests as req, re, os
from bs4 import BeautifulSoup as bs4
from selenium import webdriver

serverUrl = "https://kaka.china-mt.org/"


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    
}

url  = "https://kaka.china-mt.org/anime/54628/"
html = req.get(url, headers=headers).text

soup = bs4(html, 'html.parser')

movUrls = soup.find('div', class_='movurl').find_all('a')

movUrl = []

for u in movUrls:
    movUrl.append(serverUrl + u.get("href"))

videos = []
title  = []

for u in movUrl:
    driver = webdriver.Chrome()
    driver.implicitly_wait(15)

    driver.get(u)

    # FIX 1: update html AFTER selenium loads page
    html = driver.page_source
    soup = bs4(html, 'html.parser')
    video = soup.find('title').string.split('-')[0]

    # FIX 2: ensure we are at top level, then switch
    driver.switch_to.default_content()
    driver.switch_to.default_content()

    iframe = driver.find_element("tag name", "iframe")
    driver.switch_to.frame(iframe)


    # FIX 3: correct object
    html = driver.page_source
    soup = bs4(html, 'html.parser')

    title_tag = soup.find('title')
    tname = title_tag.string.split(' ')[0] if title_tag and title_tag.string else ''

    thtml = re.findall(
        r'https?://[^\s\'"]+\.mp4',
        html
    )

    # FIX 4: avoid string + list crash
    if thtml:
        title.append(video)
        videos.append(thtml)

    # FIX 5: correct object
    driver.quit()


"""Download"""

downloadPath = '../Downloaded Videos'
os.makedirs(downloadPath, exist_ok=True)   # FIX 6

i = 0
j = 0

for index, item in enumerate(videos):
    i += 1
    print("Video #{} Downloading........".format(i))

    # FIX 7: safe filename
    safe_title = re.sub(r'[\\/:*?"<>|]', '_', title[j])
    file = safe_title + '.mp4'
    j += 1

    # FIX 8: prevent IndexError
    if not videos[index]:
        continue

    vhtml = req.get(videos[index][0], headers=headers)

    with open(os.path.join(downloadPath, file), 'wb') as f:
        f.write(vhtml.content)

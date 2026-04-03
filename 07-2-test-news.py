### 07-2-test-stock.py #######################
from urllib import request
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

url = "https://news.naver.com/section/105"
target = request.urlopen(url)   #접속정보 등록
soup = BeautifulSoup(target, 'html.parser')

tag = "li.rl_item .rl_txt" #기사제목
# temp = soup.select_one(tag).get_text() # 1개만 가져올 때.
# 여러개 가져올 때.
temp = soup.select(tag)
for t in temp:
    title = t.get_text()
    print('기사제목:',title)

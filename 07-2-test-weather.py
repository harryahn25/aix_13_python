### 07-2-test-weather.py  BeautifulSoup 예제 #######################
from urllib import request
from bs4 import BeautifulSoup

url = "https://search.naver.com/search.naver?sm=tab_hty.top&where=nexearch&ssc=tab.nx.all&query=%EB%AF%B8%EC%84%B8%EB%A8%BC%EC%A7%80+%EC%84%9C%EC%9A%B8&oquery=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4+%EC%84%9C%EC%9A%B8"
target = request.urlopen(url)   #접속정보 등록
soup = BeautifulSoup(target, 'html.parser')

tag = "div.temperature_fext" #온도
temp = soup.select_one(tag).get_text() #포함한 모든 글자
print('temp:',temp)  # temp:  현재 온도12.6° 

### 07-2-exercise.py  서울 미세 먼지(오전/오후) 예제 #######################
from urllib import request
from bs4 import BeautifulSoup

url = "https://search.naver.com/search.naver?sm=tab_hty.top&where=nexearch&ssc=tab.nx.all&query=%EB%AF%B8%EC%84%B8%EB%A8%BC%EC%A7%80+%EC%84%9C%EC%9A%B8&oquery=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4+%EC%84%9C%EC%9A%B8"
target = request.urlopen(url)   #접속정보 등록
soup = BeautifulSoup(target, 'html.parser')

### 미세 먼지 오전
tag = "div.detail_info.lv3 > dl" #포함한 모든 글자
temp = soup.select_one(tag).get_text()
temp = temp.strip() #앞뒤공백 삭제
temp = ' '.join(temp.split()) #모든 공백을 1개 공백으로 압축
print('temp:', temp)

### 미세 먼지 오후
tag = "div.detail_info.lv2 > dl" #포함한 모든 글자
temp = soup.select_one(tag).get_text()
temp = temp.strip() #앞뒤공백 삭제
temp = ' '.join(temp.split()) #모든 공백을 1개 공백으로 압축
print('temp:', temp)

# temp: 오전 한때나쁨 야외활동 주의하세요.
# temp: 오후 보통 대기오염도 높지 않아요.

# temp = temp.strip() #앞뒤공백 삭제
# temp = ' '.join(temp.split()) #모든 공백을 1개 공백으로 압축
# temp = temp.split() 

# temp = soup.select("dd.lvl")
# print(list(temp))  # temp:  현재 온도12.6° 


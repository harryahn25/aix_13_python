### 07-2-test-weather2.py  BeautifulSoup 예제 #######################
from urllib import request
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

# 함수 선언 (도시이름 입력 후 현재온도 return)
def get_weather(city):
    city = quote_plus(city)
    url = "https://search.naver.com/search.naver?sm=tab_sug.top&where=nexearch&ssc=tab.nx.all&query=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4+%EC%84%9C%EC%9A%B8&oquery=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4&tqi=jN878sqXKZwsskOzPsh-418466&acq=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4+city"
    target = request.urlopen(url)   #접속정보 등록
    soup = BeautifulSoup(target, 'html.parser')

    tag = "div.temperature_text" #온도

    # 포함한 모든 글자 추출
    temp = soup.select_one(tag).get_text() #포함한 모든 글자
    return temp
    
city = '수원'
ans = get_weather(city)
print(f'{city} 온도는 {ans}')
### 07-2-test-weather3.py  BeautifulSoup 예제 #######################
from urllib import request
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

# 함수 선언 (도시이름 입력 후 현재온도 return)
def get_weather(city):
    city = quote_plus(city)
    url = "https://search.naver.com/search.naver?sm=tab_sug.top&where=nexearch&ssc=tab.nx.all&query=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4+%EC%84%9C%EC%9A%B8&oquery=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4&tqi=jN878sqXKZwsskOzPsh-418466&acq=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4+city"
    target = request.urlopen(url)   #접속정보 등록
    soup = BeautifulSoup(target, 'html.parser')

    #포함한 모든 글자 추출
    tag = "div.temperature_text" #온도
    mytemp = soup.select_one(tag).get_text().strip() #공백이 많음
    tag = "div.temperature_info" #습도, 날씨, 풍량
    # 포함한 모든 글자 추출
    temp = soup.select_one(tag).get_text() #공백이 많음
    temp = temp.strip() #앞뒤공백 삭제
    temp = ' '.join(temp.split()) #모든 공백을 1개 공백으로 압축
    temp = temp.split() 
    return {
        'temp':mytemp, #현재 온도
        'yestd':temp[1]+" "+temp[2], #어제보다
        'weather':temp[3], #날씨
        'humd':temp[7], #습도
        'windd':temp[8], #풍향
        'winds':temp[9], #풍속
    }    
    
city = '수원'
ans = get_weather(city)
print(f'{city} 온도는 {ans}')

# 수원 온도는 {'temp': '현재 온도16.0°', 'yestd': '2.5° 높아요', 'weather': '구름많음', 'humd': '50%', 'windd': '동풍', 'winds': '1.6m/s'}
# 수원 온도는 {'yestd': '1.6° 높아요', 'weather': '구름많음', 'humd': '53%', 'windd': '북동풍', 'winds': '2.1m/s'}
# 수원 온도는 어제보다 1.6° 높아요 구름많음 체감 15.1° 습도 53% 북동풍 2.1m/s
# 수원 온도는 ['어제보다', '1.6°', '높아요', '구름많음', '체감', '15.1°', '습도', '53%', '북동풍', '2.1m/s']
#                0          1       2         3         4       5        6     7       8       9        

# 1,2,3,5,7,8,9
### 07-2-test.py  BeautifulSoup 예제 #######################
from urllib import request
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

msg= f'날씨를 알고 싶은 도시를 입력하세요 >> '
city = input(msg)

city = quote_plus(city)
url = "https://search.naver.com/search.naver?where=nexearch&sm=top_sug.pre&fbm=0&acr=2&acq=%EC%9D%BC%EA%B8%B0%EC%98%88&qdt=0&ie=utf8&query=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4+"+city
target = request.urlopen(url)
soup = BeautifulSoup(target, 'html.parser')

temp = soup.select_one("div.temperature_text").get_text()
print('temp=', temp)
hum = soup.select_one("dl.summary_list").get_text()
print('현재날씨 :', hum)
a = hum.strip().split(' ')
print('습도 = ', a[5])

print('end')

# 날씨를 알고 싶은 도시를 입력하세요 >> 성남
# temp=  현재 온도16.8° 
# 현재날씨 :   체감 16.8°   습도 26%   서풍 2.3m/s  
# 습도 =  26%
# end




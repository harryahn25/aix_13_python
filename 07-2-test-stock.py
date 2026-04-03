### 07-2-test-stock.py #######################
from urllib import request
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

def get_stock(jongmok="삼성전자"):
    jongmok = quote_plus(jongmok)
    url = "https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query=%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90+%EC%A3%BC%EA%B0%80"+jongmok
    target = request.urlopen(url)   #접속정보 등록
    soup = BeautifulSoup(target, 'html.parser')

    tag = "a._target" #주가
    temp = soup.select_one(tag).get_text() #포함한 모든 글자

    temp = ' '.join(temp.split()) #모든 공백을 1개 공백으로 압축
    temp = temp.split()

    result[temp[0]] = temp[1] # 위의 result에 추가!
    
    return result

get_stock()


### my_util.py  BeautifulSoup 예제 #######################
from urllib import request
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

# 함수 선언 (도시이름 입력 후 현재온도 return)
def get_weather(city="서울"):
    city = quote_plus(city)
    url = "https://search.naver.com/search.naver?sm=tab_hty.top&where=nexearch&ssc=tab.nx.all&query=%EB%AF%B8%EC%84%B8%EB%A8%BC%EC%A7%80+%EC%84%9C%EC%9A%B8&oquery=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4+%EC%84%9C%EC%9A%B8"
    #포함한 모든 글자 추출
    tag = "div.temperature_text" #온도
    target = request.urlopen(url)   #접속정보 등록
    soup = BeautifulSoup(target, 'html.parser')

    mytemp = soup.select_one(tag).get_text() #공백이 많음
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

def get_dust(city="서울"):
    city = quote_plus(city)
    url = "https://search.naver.com/search.naver?sm=tab_hty.top&where=nexearch&ssc=tab.nx.all&query=%EB%AF%B8%EC%84%B8%EB%A8%BC%EC%A7%80+%EC%84%9C%EC%9A%B8&oquery=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4"+city
    target = request.urlopen(url)   #접속정보 등록
    soup = BeautifulSoup(target, 'html.parser')
    
    ### 미세 먼지 오전
    tag = "div.detail_info.lv3 > dl" # 'lv3' tag (오전)
    temp = soup.select_one(tag).get_text()
    temp = temp.strip() #앞뒤공백 삭제
    temp = ' '.join(temp.split()) #모든 공백을 1개 공백으로 압축
    temp = temp.split()
    result = {temp[0] : temp[1]}
    # print('result:', result)

    ### 미세 먼지 오후
    tag = "div.detail_info.lv2 > dl" # 'lv2' tag (오후)
    temp = soup.select_one(tag).get_text()
    temp = temp.strip() #앞뒤공백 삭제
    temp = ' '.join(temp.split()) #모든 공백을 1개 공백으로 압축
    temp = temp.split()
    result[temp[0]] = temp[1] # 위의 result에 추가!
    # print('result:', result)
    return result

if __name__ == "__main__":   
    city = '수원'
    ans = get_weather(city)
    print(f'{city} 온도는 {ans['temp']}')
    ans = get_dust(city)
    print(f'{city} 오전 미세먼지는 {ans['오전']}')
# print('__name__',__name__) # __name__ __main__

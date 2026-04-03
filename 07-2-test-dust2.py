### 07-2-test-dust2.py  서울 미세 먼지(오전/오후) 예제 #######################
from urllib import request
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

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
    return = result

get_dust()

# result: {'오전': '한때나쁨'}
# result: {'오전': '한때나쁨', '오후': '보통'}


### 1. 간단한 대화 프로그램
# v_say = input("인사말을 입력해주세요^^ >")
# if v_say in ("안녕", "안녕하세요"):
#   print("안녕하세요")
# else:
#   print(v_say)    

# 날짜/시간과 관련된 기능을 가져옵니다.
# import  datetime

# 현재 날짜/시간을 구합니다.
# v_now = datetime.datetime.now()

# 출력합니다.
# print(v_now.year,"년")
# print(v_now.month,"월")
# print(v_now.day,"일")
# print(v_now.hour,"시")
# print(v_now.minute,"분")
# print(v_now.second,"초")

# v_question = input("시간이 궁금하시면...^^ >")
# if v_question in ("지금 몇 시야?", "지금 몇 시예요?"):
#   print(v_now.hour)
#    print("지금은 {}시 입니다".format(v_now.hour))
#else:
#   print(v_question)  

### 2. 나누어 떨어지는 숫자
#   2,3,4,5 로 나누어 떨어지는지 확인
v_number = input("정수를 입력해주세요: ")
v_number = int(v_number)

if v_number % 2 == 0: 
    print("{}은 {}로 나누어 떨어지는 숫자입니다".format(v_number,"2"))
else: 
    print("{}은 {}로 나누어 떨어지는 숫자가 아닙니다".format(v_number,"2")) 

if v_number % 3 == 0: 
    print("{}은 {}로 나누어 떨어지는 숫자입니다".format(v_number,"3"))
else: 
    print("{}은 {}로 나누어 떨어지는 숫자가 아닙니다".format(v_number,"3")) 

if v_number % 4 == 0: 
    print("{}은 {}로 나누어 떨어지는 숫자입니다".format(v_number,"4"))
else: 
    print("{}은 {}로 나누어 떨어지는 숫자가 아닙니다".format(v_number,"4")) 

if v_number % 5 == 0: 
    print("{}은 {}로 나누어 떨어지는 숫자입니다".format(v_number,"5"))
else: 
    print("{}은 {}로 나누어 떨어지는 숫자가 아닙니다".format(v_number,"5")) 

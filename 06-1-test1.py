# try:
#     list1 = [10,20,30]
#     n = list1[2]
#     print(n)
# except:
#     print("오류발생!!")
# print("end")        

### 숫자로 변환되는 것들만 리스트에 넣기
list_input_a = ["52", "273", "32", "스파이", "103"]

list_number = []
for itme in list_input_a:
    try:
        float(item)
        list_number.append(item)
    except:
        pass
print("{} 내부에 있는 숫자는",format(list_input_a))
print("{}입니다.",format(list_number))

try:
    list1 = [10,20,30]
    n = list1[3]
    print(n)
except Exception as ex:
    print("오류발생")
    print('TYPE', type(ex))
    print('ex', ex)

    # TYPE <class 'IndexError'>
    # ex list index out of range

print("end")   

# try:
#     number_input_a = int(input("정수 입력> "))
# except:
#     print("정수를 입력하지 않았습니다.")
# else:
#     print("원의 반지름:", number_input_a)
#     print("원의 둘레:", 2 * 3.14 * number_input_a)
#     print("원의 넓이:", 3.14 * number_input_a * number_input_a)            
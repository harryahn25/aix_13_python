age = 3

def p():
    global age #글로벌 변수 정의!
    age = 5
    print('age', age) # local 변수

p()
print('age2', age) # global 변수
    
    
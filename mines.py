#지뢰찾기(빨리 터트리기)
# 10x10 영역에 3개의 지뢰를 매설
# 최소의 시도로 모두 터트리기

msg= ''' 
# 실력대로 해보기 
#    (초급(5x5-2),중급(7x7-4),고급(10x10-7))
# 레벨을 선택하세요
# 1 - 초급(5x5) 지뢰 2개
# 2 - 중급(7x7) 지뢰 4개
# 3 - 고급(10x10) 지뢰 6개
# 선택 레벨>> '''
while True:
    try:
        ans = input(msg)
        level = int(ans)
    except:
        print("레벨을 선택하세요(1~3)")
    else:
        break    

# 선택한 레벨(초/중/고)에 맞게 행렬/지뢰 갯수 할당
# row_col_cnt 
assign_cnt = 0
row_col_cnt = 0

if input_level == 1:
    row_col_cnt = 5
    assign_cnt = 2
else:
    if input_level == 2:
        row_col_cnt = 7
        assign_cnt = 4
    else:
        if input_level == 3:
            row_col_cnt = 10
            assign_cnt = 6
        else:
            print("숫자 1, 2, 3 중 하나의 레벨을 선택하세요")

# 지뢰의 좌표를 입력하세요(0~9,0~9) x,y>>> 3,4
mines = [] #출력
for i in range(row_col_cnt):
    mines.append(['+']*row_col_cnt) # 
nums = [] #계산용
for i in range(row_col_cnt):
    nums.append([0]*row_col_cnt)

mine_count = 0
while mine_count < row_col_cnt:
    import random
    row = random.randint(0,9)
    col = random.randint(0,9)
    #지뢰가 같은 자리인 경우 배치취소
    if nums[row][col] >= row_col_cnt: continue
    mine_count += 1 #배치지뢰 갯수 1 증가
    nums[row][col]=9
    # 이웃한 8개 방의 숫자를 1증가
    if row != 0 and col !=0 : nums[row-1][col-1] += 1  
    if row != 0  : nums[row-1][col] += 1
    if row != 0 and col != 9 : nums[row-1][col+1] += 1
    if col != 9 : nums[row][col+1] += 1
    if row != 9 and col != 9 : nums[row+1][col+1] += 1
    if row != 9  : nums[row+1][col] += 1
    if row != 9 and col != 0 : nums[row+1][col-1] += 1
    if col != 0 : nums[row][col-1] += 1
# 확인
# for n in nums:
#     print( n )

print(f'총 지뢰갯수 = {mine_count} 개') # 총 지뢰갯수 출력
remain_mine = mine_count #남은 지뢰갯수
search_mine = 0  # 찾은 횟수
try_cnt = 0 # 시도 횟수
while remain_mine != 0:
    if search_mine == mine_count: break  # 다 찾았으면 게임종료

    msg = '지뢰의 좌표를 입력하세요(0~9,0~9) x,y>>> '
    ans = input(msg)
    u_row,u_col = ans.split(',')
    u_row,u_col = int(u_row), int(u_col)
    try_cnt += 1 #시도횟수 1증가 
    if nums[u_row][u_col] >= 9: #지뢰 찾으면
        mines[u_row][u_col] = "$"
        remain_mine -= 1 #남은 지뢰수 1감소
        search_mine += 1 #찾은 횟수 1증가
        print(f'찾은 지뢰갯수 >> {search_mine} 개') # 찾은 지뢰갯수 출력    
    else:
        mines[u_row][u_col] = str(nums[u_row][u_col])
        print(f'시도횟수 >> {try_cnt} 회') # 시도횟수 출력  
    # mines 리스트 출력

    print(f'남은 지뢰갯수 = {remain_mine} 개') # 남은 지뢰갯수 출력

    for m in mines:
        print(" ".join(m))

print('게임종료\n') # 시도횟수 출력  
print(f'총시도횟수 >> {try_cnt} 회') # 시도횟수 출력  

# 지뢰의 좌표를 입력하세요(0~9,0~9) x,y>>> 9,6
# 찾은 지뢰갯수 >> 3 개
# 남은 지뢰갯수 = 0 개
# + + + + + + + + + +
# + + + + + + + + + +
# + + 0 + + + + + + +
# + + 1 1 + + 0 + + +
# + + $ + + + + 0 + +
# + + + + + 0 + + + +
# + + + + + + + + + +
# + + + + 0 + + 1 + +
# + + + + + + $ 2 0 +
# + + + + + + $ 2 + +
# 게임종료

# 총시도횟수 >> 14 회
# PS C:\Users\Admin\Documents\AI과정실습\2026-03-25>

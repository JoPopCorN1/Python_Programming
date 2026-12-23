# 비트 연산자
a=5             # 0000 0101
b=3             # 0000 0011
print(a&b)      # 0000 0001 and
print(a|b)      # 0000 0111 or
print(a^b)      # 0000 0110 xor
print(a<<b)     # 0010 1000 -> 5*2^3=40 bit shift
print(40>>3)    # 5
print(~a)       # 1111 1010 -> 0000 0101 -> 0000 0110 -> -6 => 2의 보수 계산 주의
# 멥버십 연산자
print("a" in "apple")
print(3 in [1,2,3])
# 삼항 연산자
# C: int max = a>b?a:b;
max=a if a>b else b # 참값 if 조건 else 거짓값
print("짝수" if a%2==0 else "홀수")
score=85
# 90점 이상이면 "A"
# 80점 이상이면 "B"
# 70점 이상이면 "C"
# 70점 미만이면 "D"
grade="A" if score>=90 else "B" if score>=80 else "C" if score>=70 else "D"
print(grade)
# 연산자
# 산술 연산자
a=10
b=3
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a//b)  # 몫
print(a**b)
# 10/3=3 (C) -> 10/3=3.333333 (python)
print(10/2) # 무조건 float 나옴 => /는 무조건 float
# 복합 대입 연산자
a+=4
print(a)
a-=10
print(a)
# 증감 연산자
# a++ X a+=1 O
# 비교 연산자
print(3==3.0) # True
print(3!=4) # True
print("apple"<"apble") # False
print(1<2<3)  # 1<2 and 2<3
print(1<3<2) # False
# 논리 연산자 (and or not)
print(True and True)
print(True or False)
print(not True)
# short-circuit 테스트
a=10
b=0
# print(a/b)-> error
if a>0 or a/b: # => 이미 만족하는 조건이 있으면 나머지 안봄
    print("yes")
else:
    print("no")

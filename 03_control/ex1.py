# 조건문: if문, match문
age = 17
if age >= 18:
    print("성인")
else:
    print("미성년")
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("D")
grade = "t"
match grade:  # C의 case swich 문 but fall through 없음
    case "A":
        print("우수")
    case "B":
        print("잘함")
    case "C" | "D":  # => | (or) 를 이용하여 여러게의 case를 하나로 묶을 수 있음
        print("보통")
    case _:             # _로 나머지 처리 (c의 default)
        print("알 수 없음")
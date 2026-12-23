# 불리언
# True or False
a = True
print(a, type(a))
print(1 < a) # False
print(1 > a) # False
print(1 == a) # True
print(1 != a) # False
print("apple" > "banana") # False
print("apple" > "apble") # True
# bool()
print(bool(3)) # True
print(bool(0)) # False
print(bool("hello")) # True
print(bool("")) # False
print(bool([10])) # True
print(bool([])) # False
# None 자료형
a = None
print(type(a)) # nonetype
print(bool(a)) # False
if a is None:
    print("값이 없습니다")

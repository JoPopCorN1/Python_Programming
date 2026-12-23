# 2. 패키지

# 여러 개의 모듈을 디렉터리 단위로 묶어놓은 것
# 패키지 -> 모듈 -> 함수/클래스/변수

# ===========================================================
# 1. 패키지 내 모듈 불러오기
#  - from 패키지명 import 모듈명
#  - from 패키지명.모듈명 import 함수명 (from 가져올 위치 import 가져올 대상)
# ===========================================================

from mypackage import mymath # import mymath 면 mymath 출력, from mypackage // 면 mypackage.mymath 출력 => 어디를 배이스로 지정하냐에 따라 출력값이 달라짐
from mypackage.mymath import PI,add

print(mymath.PI)
print(mymath.add(10,20))

print(PI)
print(add(30,40))

# ===========================================================
# 2. __init__에서 re-export한 것 사용하기
# ===========================================================

import mypackage as m

print(m.add(100,200)) #re export 사용 예시


url = "https://httpbin.org/get"

# re-export하지 않은 경우 세부 모듈 경로를 알아야 함
from requests import api
api.get(url)

# re-export를 한 경우에는 세부 모듈 경로를 몰라도 됨 => reexport를 하는 이유! + get은 reexport 되 있는 상태
import requests
reponse=requests.get(url)
print(reponse.status_code)
# __init__.py (패키지 초기화 파일)
# 1. 페키지를 import할 때 실행되여야 하는 초기화 코드 (환경 확인, 설정값 로드)
print("__init__") # 처음 패키지 불러올 때 출력

# 2. 패키지 메타데이터 설정 (버전 정보, 작성자)
VERSION="1.0.0"

# 3. 패키지 re-export => 사용자가 하위 폴더를 각각 import하지 않아도 한 패키지만 불러왔을 때 모든 기능을 사용할 수 있게 하기 위해서
# from mypackage.mymath import add              # 절대 임포트
from .mymath import add                         # 싱대 임포트
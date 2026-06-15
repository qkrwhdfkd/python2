from pathlib import Path # pathlib에서 path를 가져오겠다는 뜻, 'from pathlib import *' 의 경우는 pathlib의 전부를 가져오라는 뜻
# pathlib은 라이브러리, Path는 클래스
import pandas as pd

data = {
    '이름':['김우주', '이민우', '박서연'],
    '나이': [25, 34, 29],
    '직업': ['개발자', '디자이너', '강사']
}
df = pd.DataFrame(data)

# 1. 만들고 싶은 폴더와 파일명을 한번에 적어줍니다.
file_path = Path("새폴더/output_file.csv")

# 2. 폴더가 없으면 만들어라!(이거 한줄이면 끝납니다)
file_path.parent.mkdir(parents=True, exist_ok=True)

# 3. 그대로 저장
df.to_csv(file_path, index=False, encoding="utf-8-sig")
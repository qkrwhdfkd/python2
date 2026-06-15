import pandas as pd
import matplotlib.pyplot as plt

# 설치 파일명은 [pandas] 와 [matplotlib], pd와 plt는 각각 판다스, 맷플롯의 약칭

# 1. 1월부터 5월까지의 정수기 등급별 판매량 데이터 생성
데이터 = {
    "월": ["1월", "2월", "3월", "4월", "5월"],
    "싼거": [50, 65, 45, 70, 55],
    "기본": [80, 85, 90, 105, 110],
    "비싼거": [20, 35, 40, 60, 85]
}

# 2. 딕셔너리 데이터를 판다스의 DataFrame(표 형태)으로 변환
표 = pd.DataFrame(데이터)

print("=== 판다스가 조립한 최종 데이터프레임 표 ===")
# print(표)

# 상위 3개만 보기 (상위에서부터는 head, 하위에서부터는 tail)
# print(표.head(3))

# 데이터프레임의 전체 요약 정보 출력
# 표.info()

# '1월' 행의 데이터만 이름으로 가져오기 (행 인덱스가 번호로 되어있다면 df.loc[0], 행 형태로 표현할땐 loc, 하나의 값 형태를 출력하려면 iloc) 
# print(f"\n 첫 줄 노출 \n\n { 표.loc[0] }")
# print(f"\n 첫 줄의 첫번째 칸값은? \n\n { 표.iloc[0,0] }")
# 칼럼 열
# print(f"싼거 데이터열 { 표['싼거'] }" )

# 3. 데이터 시각화 (그래프 그리기) 설정
# 한글 폰트 깨짐 방지 (윈도우 기준 맑은 고딕 설정) -> rc 함수는 '기본 스타일 환경 설정'을 통째로 제어(Control)하는 기능
plt.rc('font', family='Malgun Gothic')

# # 그래프 크기 설정 및 선 그래프 그리기
plt.figure(figsize=(10, 6))
# plt.plot(표["월"], 표["싼거"], marker='s', color='#42a5f5', linewidth=2)
plt.plot(표["월"], 표["싼거"], marker='o', label="싼거 (찬물)", color='#42a5f5', linewidth=2)
plt.plot(표["월"], 표["기본"], marker='s', label="기본 (찬물+더운물)", color='#ffb74d', linewidth=2)
plt.plot(표["월"], 표["비싼거"], marker='^', label="비싼거 (얼음추가)", color='#ef5350', linewidth=2)

# # 4. 그래프 꾸미기 (제목, 축 이름, 범례)
plt.title("📈 정수기 공장 등급별 월간 판매 현황", fontsize=16, fontweight='bold', pad=15)
plt.xlabel("판매 월", fontsize=12)
plt.ylabel("판매량 (대)", fontsize=12)
# plt.grid(True, linestyle='--', alpha=0.6) # 배경 격자무늬
plt.legend(fontsize=11) # 범례 표시

# # 5. 그래프 화면에 띄우기
plt.show()
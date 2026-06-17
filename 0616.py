import pandas as pd
import matplotlib.pyplot as plt

file_path = './원본/한국언론진흥재단_뉴스빅데이터_메타데이터_노인_20011231.csv'  # 파일명을 여기에 적어주세요.

df = pd.read_csv(file_path, encoding='cp949')


plt.rcParams["font.family"] = "Malgun Gothic"  
plt.rcParams["axes.unicode_minus"] = False  

# 중복데이터제거
print('중복데이터제거',df['언론사'].unique())
print(f"총 언론사개수는 { len(df['언론사'].unique()) } 입니다.")

# df의 컬럼개수와 컬럼명만 출력
print(df.shape) # 행, 열 출력
print(df.columns) # 컬럼리스트 출력

# 결측치(na)가 있는 컬럼만 필터링
na_columns = df.columns[df.isna().any()]
print(f"결측치가 있는 컬럼은? {na_columns}")

# 통합 분류1 컬럼에서 여행 키워드가 차지하는 비율은? 
keyword = '여행'
count = df['통합 분류1'].str.contains(keyword, na=False).sum()
percentage = (count / len(df)) * 100
print(f"통합 분류1 컬럼에는 {keyword} 키워드가 약 {percentage:.2f}% 포함되어 있습니다.") # 소수점 둘째 자리까지 남기고 잘라줘. float(실수) 형태로 출력해 줘.




#---------------------------------------------------------------------------------------------------------#

# 언론사와 통합 분류1만 있는 새로운 데이터프레임을 만들어주세요.
new_df = df[['언론사', '통합 분류1']]

is_health = new_df['통합 분류1'].str.contains('건강', na=False)

# # 건강관련 기사를 쓴 언론사만 출력
print(new_df.loc[is_health, '언론사'])


#---------------------------------------------------------------------------------------------------------#

# '건강' 키워드가 포함된 행을 찾기 위한 조건
is_health = new_df['통합 분류1'].str.contains('건강', na=False)

# 건강 관련 기사를 쓴 언론사별 기사 개수 (많이 쓴 순으로 자동 정렬)
health_rank = new_df.loc[is_health, '언론사'].value_counts()

# print("---노인 건강 관련 기사 작성 언론사 순위---")
# print(health_rank)
#---------------------------------------------------------------------------------------------------------#
# 시각화 (헬스 랭크 상위 10개를 앞 변수로 저장)

top_health_rank = health_rank.head(10)

plt.figure(figsize=(10, 6)) # 10대 6 비율로 만들겠다 도화지 마련하기

plt.bar(top_health_rank.index, top_health_rank.values, color='skyblue', edgecolor='black')

# 4. 그래프 꾸미기
plt.title('노인 건강 관련 기사 작성 언론사 TOP 10', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('언론사', fontsize=12, labelpad=10)
plt.ylabel('기사 수 (개)', fontsize=12, labelpad=10)
plt.xticks(rotation=45, ha='right') # 언론사 이름이 겹치지 않도록 45도 회전
plt.grid(axis='y', linestyle='--', alpha=0.7) # y축 기준 점선 배경 추가

# 5. 그래프 출력
plt.tight_layout() # 글자나 레이아웃이 잘리지 않도록 자동 조정
plt.show()

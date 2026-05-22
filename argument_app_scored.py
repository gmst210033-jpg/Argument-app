
import streamlit as st
from openai import OpenAI

client = OpenAI()

st.set_page_config(page_title="논증 평가 챗봇", layout="wide")

st.title("논증 평가 챗봇 (점수 포함)")
st.write("논증을 평가하고 점수를 제공합니다.")

claim = st.text_area("1. 주장")
reason = st.text_area("2. 이유")
evidence = st.text_area("3. 근거")
counterargument = st.text_area("4. 예상반론")
rebuttal = st.text_area("5. 예상반론에 대한 반박")

if st.button("평가하기"):
    if not claim or not reason or not evidence:
        st.warning("주장, 이유, 근거는 반드시 입력해야 합니다.")
    else:
        prompt = f"""
다음 학생의 논증을 평가하시오.

[주장]
{claim}

[이유]
{reason}

[근거]
{evidence}

[예상반론]
{counterargument}

[반박]
{rebuttal}

평가 기준 및 점수(각 0~5점):
1. 주장의 명확성
2. 이유의 적절성
3. 근거의 타당성
4. 반론의 적절성
5. 반박의 논리성

출력 형식:
[점수]
주장: x/5
이유: x/5
근거: x/5
반론: x/5
반박: x/5
총점: x/25

[피드백]
1. 강점
2. 문제점
3. 개선 방법
4. 종합 평가
"""

        response = client.chat.completions.create(
            model="gpt-5.3",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        result = response.choices[0].message.content

        st.subheader("평가 결과")
        st.write(result)

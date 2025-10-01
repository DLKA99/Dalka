import streamlit as st
import random

# 초기화
if "secret_number" not in st.session_state:
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = "게임을 시작하세요!"

st.title("🎮 숫자 맞추기 게임")
st.write("1부터 100 사이의 숫자를 맞춰보세요!")

# 입력
guess = st.number_input("👉 숫자를 입력하세요:", min_value=1, max_value=100, step=1)
if st.button("확인"):
    st.session_state.attempts += 1
    if guess < st.session_state.secret_number:
        st.session_state.message = "🔼 Up!"
    elif guess > st.session_state.secret_number:
        st.session_state.message = "🔽 Down!"
    else:
        st.session_state.message = f"🎉 정답입니다! {st.session_state.attempts}번 만에 맞췄어요!"
        
st.write(st.session_state.message)

# 다시 시작 버튼
if st.button("🔄 다시 시작"):
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = "새 게임이 시작되었습니다!"
    st.experimental_rerun()

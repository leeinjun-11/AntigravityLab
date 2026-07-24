import streamlit as st
import random

# 페이지 기본 설정
st.set_page_config(
    page_title="🎯 업다운 숫자 맞추기 게임",
    page_icon="🎯",
    layout="centered"
)

# Custom CSS 스타일링 (프리미엄 룩앤필)
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 1.5rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 12px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .main-header h1 {
        color: white !important;
        margin-bottom: 0.5rem;
        font-weight: 700;
    }
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.9;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border: 1px solid #e9ecef;
        text-align: center;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 2.8rem;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

# Session State 초기화
if 'target_number' not in st.session_state:
    st.session_state.target_number = random.randint(1, 100)
if 'attempts' not in st.session_state:
    st.session_state.attempts = 0
if 'game_over' not in st.session_state:
    st.session_state.game_over = False
if 'history' not in st.session_state:
    st.session_state.history = []
if 'best_score' not in st.session_state:
    st.session_state.best_score = None

def reset_game():
    st.session_state.target_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.history = []
    st.session_state.last_message = None

# 헤더 섹션 (웰컴 메시지)
st.markdown("""
    <div class="main-header">
        <h1>🎯 업다운 숫자 맞추기 게임</h1>
        <p>1부터 100 사이의 비밀 숫자를 맞춰보세요! 최소한의 시도로 맞추는 것이 목표입니다.</p>
    </div>
""", unsafe_allow_html=True)

# 상태 정보 대시보드
col1, col2 = st.columns(2)
with col1:
    st.metric(label="현재 시도 횟수", value=f"{st.session_state.attempts} 회")
with col2:
    best = f"{st.session_state.best_score} 회" if st.session_state.best_score is not None else "-"
    st.metric(label="🏆 최고 기록 (최소 시도)", value=best)

st.markdown("---")

# 게임 진행 로직
if not st.session_state.game_over:
    with st.form(key="guess_form", clear_on_submit=True):
        guess_input = st.number_input(
            "1부터 100 사이의 숫자를 입력하세요:",
            min_value=1,
            max_value=100,
            step=1,
            value=50,
            help="1부터 100 사이의 정수를 입력하세요."
        )
        submit_button = st.form_submit_button(label="🚀 제출하기")

    if submit_button:
        st.session_state.attempts += 1
        guess = int(guess_input)
        target = st.session_state.target_number

        if guess < target:
            msg = f"📈 **UP!** {guess}보다 **큰** 숫자입니다."
            st.session_state.history.insert(0, {"guess": guess, "result": "UP 📈", "attempt": st.session_state.attempts})
            st.warning(msg)
        elif guess > target:
            msg = f"📉 **DOWN!** {guess}보다 **작은** 숫자입니다."
            st.session_state.history.insert(0, {"guess": guess, "result": "DOWN 📉", "attempt": st.session_state.attempts})
            st.info(msg)
        else:
            st.session_state.game_over = True
            # 최고 기록 갱신
            if st.session_state.best_score is None or st.session_state.attempts < st.session_state.best_score:
                st.session_state.best_score = st.session_state.attempts
                st.session_state.new_best = True
            else:
                st.session_state.new_best = False

            st.session_state.history.insert(0, {"guess": guess, "result": "정답! 🎉", "attempt": st.session_state.attempts})
            st.rerun()

else:
    # 정답을 맞췄을 때
    st.balloons()
    st.success(f"🎉 **정답입니다!** 비밀 숫자는 **{st.session_state.target_number}**였습니다!")
    st.subheader(f"✨ 총 **{st.session_state.attempts}번** 만에 숫자를 맞추셨습니다!")
    
    if getattr(st.session_state, 'new_best', False):
        st.markdown("🏆 **축하합니다! 최고 기록을 경신하셨습니다!**")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 다시 시도하기", type="primary"):
        reset_game()
        st.rerun()

# 히스토리 표시 (이전 시도 기록)
if st.session_state.history:
    st.markdown("---")
    st.subheader("📜 시도 기록")
    for item in st.session_state.history:
        col_att, col_num, col_res = st.columns([1, 2, 3])
        with col_att:
            st.caption(f"{item['attempt']}회차")
        with col_num:
            st.write(f"입력: **{item['guess']}**")
        with col_res:
            if "정답" in item['result']:
                st.markdown(f"🟢 **{item['result']}**")
            elif "UP" in item['result']:
                st.markdown(f"🟠 **{item['result']}**")
            else:
                st.markdown(f"🔵 **{item['result']}**")

# 게임 초기화 버튼 (사이드바 또는 하단)
with st.sidebar:
    st.header("⚙️ 게임 설정")
    st.write("게임 진행 정보를 재설정하거나 새 숫자로 시작합니다.")
    if st.button("🔄 게임 초기화"):
        reset_game()
        st.rerun()

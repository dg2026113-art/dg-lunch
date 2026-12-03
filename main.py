import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 표시될 제목과 아이콘을 정합니다)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered"
)

# 2. 앱 화면 맨 위에 큰 제목과 날짜 안내 보여주기
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("오늘 급식 메뉴에 좋아요(❤️) 또는 싫어요(💔) 버튼을 눌러 보세요! 신나는 효과가 나타납니다.")
st.divider() # 화면을 깔끔하게 나누는 구분선입니다

# 3. 점심 메뉴 목록을 리스트(List)로 만들기
lunch_menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 4. 각 메뉴의 좋아요(하트)와 싫어요 개수를 저장할 공간 만들기 (session_state)
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in lunch_menus}

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {menu: 0 for menu in lunch_menus}

# 어떤 애니메이션 효과를 보여줄지 기억하는 변수 만들기
# (st.rerun()으로 화면이 새로고침된 직후에 효과를 실행하기 위해 필요합니다)
if "effect" not in st.session_state:
    st.session_state.effect = None

# 5. 저장된 효과가 있다면 화면에 실행하기
if st.session_state.effect == "like":
    st.balloons()  # 화면 전체에 알록달록한 풍선이 날아오르는 기본 효과입니다
    st.toast("좋아요를 눌렀어요! 맛있는 급식 시간 되세요! 🎉", icon="❤️")  # 우측 하단 작은 알림창
    st.session_state.effect = None  # 효과를 한 번 보여준 뒤에는 다시 비워줍니다

elif st.session_state.effect == "dislike":
    st.snow()  # 화면 전체에 차가운 눈송이가 내리는 기본 효과입니다
    st.toast("아쉬운 메뉴였군요! 다음엔 더 맛있는 메뉴가 나오길! ❄️", icon="💔")
    st.session_state.effect = None

# 6. 메뉴를 한 줄씩 화면에 보여주고 좋아요 & 싫어요 버튼 달기
for menu in lunch_menus:
    # 한 줄을 왼쪽(메뉴 이름), 가운데(좋아요 버튼), 오른쪽(싫어요 버튼) 세 칸으로 나눕니다
    col1, col2, col3 = st.columns([2.5, 1, 1])

    with col1:
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        current_likes = st.session_state.likes[menu]
        if st.button(f"❤️ {current_likes}", key=f"{menu}_like", use_container_width=True):
            st.session_state.likes[menu] += 1
            st.session_state.effect = "like"  # 좋아요 효과 예약!
            st.rerun()

    with col3:
        current_dislikes = st.session_state.dislikes[menu]
        if st.button(f"💔 {current_dislikes}", key=f"{menu}_dislike", use_container_width=True):
            st.session_state.dislikes[menu] += 1
            st.session_state.effect = "dislike"  # 싫어요 효과 예약!
            st.rerun()

st.divider()

# 7. 전체 좋아요 및 싫어요 합계 보여주기
total_likes = sum(st.session_state.likes.values())
total_dislikes = sum(st.session_state.dislikes.values())

st.info(f"📊 전체 반응 합계 — ❤️ 좋아요: **{total_likes}개**  |  💔 싫어요: **{total_dislikes}개**")

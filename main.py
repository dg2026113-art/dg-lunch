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
st.write("오늘 급식 메뉴에 좋아요(❤️) 또는 싫어요(💔) 버튼을 눌러 보세요!")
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
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 숫자가 0으로 초기화되지 않도록 st.session_state에 각각 저장합니다.
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in lunch_menus}

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {menu: 0 for menu in lunch_menus}

# 5. 메뉴를 한 줄씩 화면에 보여주고 좋아요 & 싫어요 버튼 달기
for menu in lunch_menus:
    # 한 줄을 왼쪽(메뉴 이름), 가운데(좋아요 버튼), 오른쪽(싫어요 버튼) 세 칸으로 나눕니다 (비율 2.5 : 1 : 1)
    col1, col2, col3 = st.columns([2.5, 1, 1])

    with col1:
        # 메뉴 이름을 글자로 한 줄씩 굵게 표시합니다
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        # 현재 이 메뉴가 받은 좋아요(하트) 개수를 가져옵니다
        current_likes = st.session_state.likes[menu]
        
        # 좋아요 버튼을 만들고, 버튼 글자에 현재 하트 수를 함께 보여줍니다
        # 좋아요와 싫어요 버튼이 겹치지 않도록 key 이름에 "_like"를 붙여 구분합니다
        if st.button(f"❤️ {current_likes}", key=f"{menu}_like", use_container_width=True):
            st.session_state.likes[menu] += 1
            st.rerun()

    with col3:
        # 현재 이 메뉴가 받은 싫어요 개수를 가져옵니다
        current_dislikes = st.session_state.dislikes[menu]
        
        # 싫어요 버튼을 만들고, 버튼 글자에 현재 싫어요 수를 함께 보여줍니다
        # key 이름에 "_dislike"를 붙여 좋아요 버튼과 구분합니다
        if st.button(f"💔 {current_dislikes}", key=f"{menu}_dislike", use_container_width=True):
            st.session_state.dislikes[menu] += 1
            st.rerun()

st.divider()

# 6. 전체 좋아요 및 싫어요 합계 보여주기
total_likes = sum(st.session_state.likes.values())
total_dislikes = sum(st.session_state.dislikes.values())

st.info(f"📊 전체 반응 합계 — ❤️ 좋아요: **{total_likes}개**  |  💔 싫어요: **{total_dislikes}개**")

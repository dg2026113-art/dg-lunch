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
st.write("오늘 급식 메뉴 사진을 보고 좋아요(❤️) 또는 싫어요(💔) 버튼을 눌러 보세요!")
st.divider()

# 3. 점심 메뉴 이름과 그림 주소를 딕셔너리(Dictionary)로 묶어 정리하기
lunch_menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# 4. 각 메뉴의 좋아요(하트)와 싫어요 개수를 저장할 공간 만들기 (session_state)
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in lunch_menus}

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {menu: 0 for menu in lunch_menus}

# 버튼 클릭 후 보여줄 애니메이션 효과를 기억하는 변수 만들기
if "effect" not in st.session_state:
    st.session_state.effect = None

# 5. 저장된 효과가 있다면 화면에 실행하기
if st.session_state.effect == "like":
    st.balloons()
    st.toast("좋아요를 눌렀어요! 맛있는 급식 시간 되세요! 🎉", icon="❤️")
    st.session_state.effect = None

elif st.session_state.effect == "dislike":
    st.snow()
    st.toast("아쉬운 메뉴였군요! 다음엔 더 맛있는 메뉴가 나오길! ❄️", icon="💔")
    st.session_state.effect = None

# 6. 메뉴 그림, 메뉴 이름, 좋아요 & 싫어요 버튼을 한 줄씩 배치하기
for menu, img_url in lunch_menus.items():
    col_img, col_name, col_like, col_dislike = st.columns(
        [1, 2.2, 1, 1],
        vertical_alignment="center"
    )

    with col_img:
        st.image(img_url, width=80)

    with col_name:
        st.markdown(f"#### {menu}")

    with col_like:
        current_likes = st.session_state.likes[menu]
        if st.button(f"❤️ {current_likes}", key=f"{menu}_like", use_container_width=True):
            st.session_state.likes[menu] += 1
            st.session_state.effect = "like"
            st.rerun()

    with col_dislike:
        current_dislikes = st.session_state.dislikes[menu]
        if st.button(f"💔 {current_dislikes}", key=f"{menu}_dislike", use_container_width=True):

import streamlit as st

st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("오늘 급식 메뉴 사진을 보고 좋아요(❤️) 또는 싫어요(💔) 버튼을 눌러 보세요!")

# 점심 메뉴 이름과 그림 주소
lunch_menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 점수 저장 공간 초기화
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in lunch_menus}

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {menu: 0 for menu in lunch_menus}

if "effect" not in st.session_state:
    st.session_state.effect = None

# 버튼 클릭 효과 실행
if st.session_state.effect == "like":
    st.balloons()
    st.toast("좋아요를 눌렀어요! 맛있는 급식 시간 되세요! 🎉", icon="❤️")
    st.session_state.effect = None

if st.session_state.effect == "dislike":
    st.snow()
    st.toast("아쉬운 메뉴였군요! 다음엔 더 맛있는 메뉴가 나오길! ❄️", icon="💔")
    st.session_state.effect = None

# 버튼 클릭 시 실행할 함수
def click_like(menu_name):
    st.session_state.likes[menu_name] += 1
    st.session_state.effect = "like"

def click_dislike(menu_name):
    st.session_state.dislikes[menu_name] += 1
    st.session_state.effect = "dislike"

st.divider()

# 가장 인기 많은 1위 메뉴를 맨 위에 왕관과 함께 띄우기
best_menu = max(st.session_state.likes, key=st.session_state.likes.get)
best_likes = st.session_state.likes[best_menu]

if best_likes > 0:
    st.markdown("### 👑 오늘의 최고 인기 메뉴")
    c1, c2 = st.columns([1, 3], vertical_alignment="center")
    c1.image(lunch_menus[best_menu], width=90)
    c2.success(f"**👑 1위: {best_menu}** (❤️ {best_likes}표)")
else:
    st.info("👑 아직 투표 전이에요! 마음에 드는 메뉴에 첫 번째 하트(❤️)를 눌러 1위를 만들어 주세요!")

st.divider()

# 메뉴 한 줄씩 화면에 출력
for menu, img_url in lunch_menus.items():
    cols = st.columns([1, 2.2, 1, 1], vertical_alignment="center")
    cols[0].image(img_url, width=80)
    cols[1].markdown(f"#### {menu}")

    like_count = st.session_state.likes[menu]
    cols[2].button(f"❤️ {like_count}", key=f"{menu}_like", on_click=click_like, args=(menu,), use_container_width=True)

    dislike_count = st.session_state.dislikes[menu]
    cols[3].button(f"💔 {dislike_count}", key=f"{menu}_dislike", on_click=click_dislike, args=(menu,), use_container_width=True)

st.divider()

# 전체 합계 표시
total_likes = sum(st.session_state.likes.values())
total_dislikes = sum(st.session_state.dislikes.values())
st.info(f"📊 전체 반응 합계 — ❤️ 좋아요: **{total_likes}개**  |  💔 싫어요: **{total_dislikes}개**")

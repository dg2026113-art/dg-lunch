import streamlit as st

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered",
)

# 배경 및 카드 스타일 CSS
css = """
<style>
.stApp {
    background: linear-gradient(135deg, #FFFDF7, #FCE4EC);
}
div[data-testid="stHorizontalBlock"] {
    background-color: rgba(255, 255, 255, 0.85);
    padding: 12px 16px;
    border-radius: 16px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
    margin-bottom: 10px;
}
img {
    border-radius: 12px;
}
</style>
"""
st.markdown(css, unsafe_allow_html=True)

st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("마음에 드는 메뉴에 ❤️ 또는 💔 버튼을 눌러 보세요!")

# 점심 메뉴와 그림 주소
base = "https://greatsong.github.io/screens/meal/d/"
menus = {
    "친환경잡곡밥": base + "c53d23e437.webp",
    "꿀호떡": base + "59b516dc57.webp",
    "설렁탕": base + "5e8289afa5.webp",
    "고등어무조림": base + "99642e7234.webp",
    "시금치나물": base + "84e0a53dd7.webp",
    "미트볼데리야끼볶음": base + "9a1ecd6e01.webp",
    "배추김치": base + "5c64fa15e3.webp",
}

# 점수 저장 공간 초기화
if "likes" not in st.session_state:
    st.session_state.likes = {m: 0 for m in menus}

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {m: 0 for m

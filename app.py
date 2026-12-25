from pathlib import Path
import pandas as pd
import streamlit as st

try:
    import plotly.express as px
    import plotly.graph_objects as go
    HAS_PLOTLY = True
except ModuleNotFoundError:
    HAS_PLOTLY = False

st.set_page_config(
    page_title="Faker | Quỷ Vương Bất Tử - Hồ Sơ Huyền Thoại",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
    .main { background-color: #0e1117; }
    .stMetric {
        background-color: #1c1f26;
        padding: 14px;
        border-radius: 10px;
        border-left: 5px solid #e2012d;
    }
    .highlight-card {
        background-color: #1c1f26;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #333;
        margin-bottom: 14px;
    }
    .highlight-card:hover { border-color: #e2012d; }
    h1, h2, h3 { color: #f5f5f5; }
    .t1-red { color: #e2012d; font-weight: bold; }
    a.custom-link { color: #ff4b4b; text-decoration: none; font-weight: bold; }
    a.custom-link:hover { text-decoration: underline; }
</style>
""",
    unsafe_allow_html=True,
)

BASE_DIR = Path(__file__).parent


def get_main_image() -> Path | None:
    for name in ["image.png", "faker.jpg", "faker_2023.jpg", "images/image.png", "images/faker.jpg"]:
        p = BASE_DIR / name
        if p.exists():
            return p
    for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp"):
        files = sorted(BASE_DIR.glob(ext))
        if files:
            return files[0]
    return None


def show_faker_image(caption: str = "Faker — Biểu tượng LMHT"):
    img_path = get_main_image()
    if img_path is not None:
        st.image(str(img_path), caption=caption, use_container_width=True)
    else:
        st.info("Chưa tìm thấy file ảnh trong thư mục gốc của repo.")


def load_championships_data():
    data = [
        {"Năm": 2013, "Giải đấu": "CKTG (Worlds)", "Đội tuyển": "SKT T1 K", "Đối thủ chung kết": "Royal Club", "Tỷ số": "3 - 0", "Địa điểm": "Los Angeles, Mỹ", "MVP": "Faker"},
        {"Năm": 2015, "Giải đấu": "CKTG (Worlds)", "Đội tuyển": "SKT T1", "Đối thủ chung kết": "KOO Tigers", "Tỷ số": "3 - 1", "Địa điểm": "Berlin, Đức", "MVP": "MaRin"},
        {"Năm": 2016, "Giải đấu": "MSI", "Đội tuyển": "SKT T1", "Đối thủ chung kết": "CLG", "Tỷ số": "3 - 0", "Địa điểm": "Thượng Hải, Trung Quốc", "MVP": "Faker"},
        {"Năm": 2016, "Giải đấu": "CKTG (Worlds)", "Đội tuyển": "SKT T1", "Đối thủ chung kết": "Samsung Galaxy", "Tỷ số": "3 - 2", "Địa điểm": "Los Angeles, Mỹ", "MVP": "Faker"},
        {"Năm": 2017, "Giải đấu": "MSI", "Đội tuyển": "SKT T1", "Đối thủ chung kết": "G2 Esports", "Tỷ số": "3 - 1", "Địa điểm": "Rio de Janeiro, Brazil", "MVP": "Wolf"},
        {"Năm": 2023, "Giải đấu": "CKTG (Worlds)", "Đội tuyển": "T1", "Đối thủ chung kết": "Weibo Gaming", "Tỷ số": "3 - 0", "Địa điểm": "Seoul, Hàn Quốc", "MVP": "Zeus"},
        {"Năm": 2024, "Giải đấu": "Esports World Cup", "Đội tuyển": "T1", "Đối thủ chung kết": "Top Esports", "Tỷ số": "3 - 1", "Địa điểm": "Riyadh, Ả Rập Xê Út", "MVP": "Faker"},
        {"Năm": 2024, "Giải đấu": "CKTG (Worlds)", "Đội tuyển": "T1", "Đối thủ chung kết": "Bilibili Gaming", "Tỷ số": "3 - 2", "Địa điểm": "London, Anh", "MVP": "Faker"},
    ]
    return pd.DataFrame(data)


def load_lck_data():
    lck = [
        ("2013", "OGN Champions Summer", "KT Rolster Bullets", "3 - 2"),
        ("2014", "OGN Champions Winter", "Samsung Ozone", "3 - 0"),
        ("2015", "LCK Spring", "GE Tigers", "3 - 0"),
        ("2015", "LCK Summer", "KT Rolster", "3 - 0"),
        ("2016", "LCK Spring", "ROX Tigers", "3 - 1"),
        ("2017", "LCK Spring", "KT Rolster", "3 - 0"),
        ("2019", "LCK Spring", "Griffin", "3 - 0"),
        ("2019", "LCK Summer", "Griffin", "3 - 1"),
        ("2020", "LCK Spring", "Gen.G", "3 - 0"),
        ("2022", "LCK Spring", "Gen.G", "3 - 1"),
    ]
    return pd.DataFrame(lck, columns=["Năm", "Mùa giải", "Đối thủ", "Tỷ số"])


def load_tournaments_summary():
    return pd.DataFrame({
        "Giải đấu": ["LCK (Hàn Quốc)", "CKTG (Worlds)", "MSI", "Asian Games"],
        "Số lần tham dự": [24, 9, 7, 2],
        "Số lần vô địch": [10, 5, 2, 1],
        "Số lần Á quân": [5, 2, 2, 1],
    })


with st.sidebar:
    st.markdown("## 🔴 T1 ESPORTS")
    st.title("FAKER HUB")
    st.caption("Lee Sang-hyeok | The Unkillable Demon King")
    if not HAS_PLOTLY:
        st.caption("Đang dùng biểu đồ mặc định của Streamlit.")
    st.divider()

    menu = st.radio(
        "Chọn chuyên mục:",
        [
            "🏠 Tổng quan & Hồ sơ",
            "🏆 Lịch sử Vô địch & Đối thủ",
            "⏳ Cột mốc & Dòng thời gian",
            "📊 Thống kê Tham dự giải",
            "🎬 Thư viện Highlights & Liên kết",
        ],
    )

    st.divider()
    st.markdown("### Liên kết nhanh")
    st.markdown(
        "- [Trang chủ T1 Esports](https://www.t1.gg/)\n"
        "- [Leaguepedia: Faker](https://lol.fandom.com/wiki/Faker)\n"
        "- [Kênh YouTube chính thức](https://www.youtube.com/@T1_Faker)\n"
        "- [Instagram: @faker](https://www.instagram.com/faker/)"
    )

if menu == "🏠 Tổng quan & Hồ sơ":
    col_img, col_info = st.columns([1, 2], gap="large")
    with col_img:
        show_faker_image("Faker — Biểu tượng LMHT")
    with col_info:
        st.markdown("<h1>LEE <span class='t1-red'>'FAKER'</span> SANG-HYEOK</h1>", unsafe_allow_html=True)
        st.markdown("#### *'Con đường này dẫn đến nơi đâu? Tất cả các con đường đều dẫn đến tôi.'*")
        st.write(
            "Faker (sinh ngày 7 tháng 5 năm 1996) là tuyển thủ Liên Minh Huyền Thoại chuyên nghiệp "
            "gắn liền với SK Telecom T1 / T1 từ năm 2013."
        )
        r1_c1, r1_c2 = st.columns(2)
        r1_c1.metric("CKTG", "5 lần", "Kỷ lục")
        r1_c2.metric("LCK", "10 lần", "Kỷ lục")
        r2_c1, r2_c2 = st.columns(2)
        r2_c1.metric("MSI", "2 lần", "2016, 2017")
        r2_c2.metric("Asian Games", "1 HCV", "2022")

    st.divider()
    st.subheader("📋 Thông tin cơ bản")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**Tên thật:** Lee Sang-hyeok (이상혁)")
        st.markdown("**Ngày sinh:** 07/05/1996")
        st.markdown("**Quốc tịch:** Hàn Quốc 🇰🇷")
    with c2:
        st.markdown("**Đội tuyển:** T1 (2013 - nay)")
        st.markdown("**Vị trí:** Đường giữa (Mid Laner)")
        st.markdown("**Vai trò:** Đội trưởng / Đồng sở hữu T1")
    with c3:
        st.markdown("**Tướng tủ:** Azir, Orianna, Ahri, LeBlanc, Ryze, Zed")
        st.markdown("**Danh hiệu đặc biệt:** Hall of Legends #1 (2024)")
        st.markdown("**Huy hiệu:** MVP CKTG 2016 & 2024")

elif menu == "🏆 Lịch sử Vô địch & Đối thủ":
    st.title("🏆 Bảng Vàng Thành Tích & Các Đối Thủ Đánh Bại")
    tab1, tab2 = st.tabs(["🌍 Giải Quốc Tế (CKTG, MSI, EWC)", "🇰🇷 Giải Quốc Nội (LCK - 10 Lần)"])

    with tab1:
        df_int = load_championships_data()
        events = st.multiselect("Lọc theo giải đấu:", df_int["Giải đấu"].unique(), default=df_int["Giải đấu"].unique())
        st.dataframe(df_int[df_int["Giải đấu"].isin(events)], use_container_width=True, hide_index=True)

    with tab2:
        df_lck = load_lck_data()
        st.dataframe(df_lck, use_container_width=True, hide_index=True)
        opp = df_lck["Đối thủ"].value_counts().reset_index()
        opp.columns = ["Đối thủ", "Số lần thua Faker ở CK LCK"]
        if HAS_

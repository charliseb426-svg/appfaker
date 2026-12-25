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
        ("2022", "LC

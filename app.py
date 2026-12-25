import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------
# 1. CẤU HÌNH TRANG & CSS TÙY CHỈNH (T1 THEME)
# ---------------------------------------------------------
st.set_page_config(
    page_title="Faker | Quỷ Vương Bất Tử - Hồ Sơ Huyền Thoại",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS để tạo phong cách T1 (Đen - Đỏ - Vàng Gold)
st.markdown(
    """
<style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #1c1f26;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #e2012d;
    }
    .highlight-card {
        background-color: #1c1f26;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #333;
        margin-bottom: 15px;
        transition: transform 0.2s;
    }
    .highlight-card:hover {
        border-color: #e2012d;
    }
    h1, h2, h3 {
        color: #f5f5f5;
    }
    .t1-red {
        color: #e2012d;
        font-weight: bold;
    }
    .gold-text {
        color: #ffd700;
        font-weight: bold;
    }
    a.custom-link {
        color: #ff4b4b;
        text-decoration: none;
        font-weight: bold;
    }
    a.custom-link:hover {
        text-decoration: underline;
    }
</style>
""",
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# 2. DỮ LIỆU ĐƯỢC CẤU TRÚC LOGIC (DATA LAYER)
# ---------------------------------------------------------
def load_championships_data():
  # Dữ liệu các lần vô địch CKTG (Worlds) và MSI
  data = [
      {
          "Năm": 2013,
          "Giải đấu": "CKTG (Worlds)",
          "Đội tuyển": "SKT T1 K",
          "Đối thủ chung kết": "Royal Club",
          "Tỷ số": "3 - 0",
          "Địa điểm": "Los Angeles, Mỹ",
          "MVP": "Faker",
      },
      {
          "Năm": 2015,
          "Giải đấu": "CKTG (Worlds)",
          "Đội tuyển": "SKT T1",
          "Đối thủ chung kết": "KOO Tigers",
          "Tỷ số": "3 - 1",
          "Địa điểm": "Berlin, Đức",
          "MVP": "MaRin",
      },
      {
          "Năm": 2016,
          "Giải đấu": "MSI",
          "Đội tuyển": "SKT T1",
          "Đối thủ chung kết": "CLG",
          "Tỷ số": "3 - 0",
          "Địa điểm": "Thượng Hải, Trung Quốc",
          "MVP": "Faker",
      },
      {
          "Năm": 2016,
          "Giải đấu": "CKTG (Worlds)",
          "Đội tuyển": "SKT T1",
          "Đối thủ chung kết": "Samsung Galaxy",
          "Tỷ số": "3 - 2",
          "Địa điểm": "Los Angeles, Mỹ",
          "MVP": "Faker",
      },
      {
          "Năm": 2017,
          "Giải đấu": "MSI",
          "Đội tuyển": "SKT T1",
          "Đối thủ chung kết": "G2 Esports",
          "Tỷ số": "3 - 1",
          "Địa điểm": "Rio de Janeiro, Brazil",
          "MVP": "Wolf",
      },
      {
          "Năm": 2023,
          "Giải đấu": "CKTG (Worlds)",
          "Đội tuyển": "T1",
          "Đối thủ chung kết": "Weibo Gaming",
          "Tỷ số": "3 - 0",
          "Địa điểm": "Seoul, Hàn Quốc",
          "MVP": "Zeus",
      },
      {
          "Năm": 2024,
          "Giải đấu": "Esports World Cup",
          "Đội tuyển": "T1",
          "Đối thủ chung kết": "Top Esports",
          "Tỷ số": "3 - 1",
          "Địa điểm": "Riyadh, Ả Rập Xê Út",
          "MVP": "Faker",
      },
      {
          "Năm": 2024,
          "Giải đấu": "CKTG (Worlds)",
          "Đội tuyển": "T1",
          "Đối thủ chung kết": "Bilibili Gaming",
          "Tỷ số": "3 - 2",
          "Địa điểm": "London, Anh",
          "MVP": "Faker",
      },
  ]
  return pd.DataFrame(data)


def load_lck_data():
  # Dữ liệu 10 chức vô địch LCK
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
  # Tổng số lần tham dự và thành tích tại các giải lớn
  data = {
      "Giải đấu": ["LCK (Hàn Quốc)", "CKTG (Worlds)", "MSI", "Asian Games"],
      "Số lần tham dự": [24, 9, 7, 2],
      "Số lần vô địch": [10, 5, 2, 1],
      "Số lần Á quân": [5, 2, 2, 1],
  }
  return pd.DataFrame(data)


# ---------------------------------------------------------
# 3. THANH ĐIỀU HƯỚNG BÊN TRÁI (SIDEBAR)
# ---------------------------------------------------------
with st.sidebar:
  st.image(
      "https://upload.wikimedia.org/wikipedia/en/thumb/f/f9/T1_logo.svg/1200px-T1_logo.svg.png",
      width=120,
  )
  st.title("FAKER HUB")
  st.caption("Lee Sang-hyeok | The Unkillable Demon King")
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


# ---------------------------------------------------------
# 4. NỘI DUNG TỪNG TRANG
# ---------------------------------------------------------

# --- TRANG 1: TỔNG QUAN & HỒ SƠ ---
if menu == "🏠 Tổng quan & Hồ sơ":
  col_img, col_info = st.columns([1, 2], gap="large")

  with col_img:
    # Hình ảnh Faker từ Wikimedia / nguồn công khai
    st.image(
        "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c8/Faker_at_the_2023_World_Championships.jpg/800px-Faker_at_the_2023_World_Championships.jpg",
        caption="Faker tại CKTG 2023 ở Seoul, Hàn Quốc",
        use_container_width=True,
    )

  with col_info:
    st.markdown(
        "<h1>LEE <span class='t1-red'>'FAKER'</span> SANG-HYEOK</h1>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "#### *'Con đường này dẫn đến nơi đâu? Tất cả các con đường đều dẫn"
        " đến tôi.'*"
    )
    st.write("""
        **Faker** (sinh ngày 7 tháng 5 năm 1996) là tuyển thủ Liên Minh Huyền Thoại (LMHT) chuyên nghiệp vĩ đại nhất mọi thời đại (GOAT). 
        Anh gia nhập SK Telecom T1 (nay là T1) từ năm 2013 và duy trì phong độ đỉnh cao suốt hơn một thập kỷ, 
        trở thành biểu tượng bất tử của thể thao điện tử (Esports) toàn cầu.
        """)

    # Bảng chỉ số nhanh
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Vô địch CKTG", "5 Lần", "Kỷ lục thế giới")
    m2.metric("Vô địch LCK", "10 Lần", "Kỷ lục Hàn Quốc")
    m3.metric("Vô địch MSI", "2 Lần", "2016, 2017")
    m4.metric("HCV Asian Games", "1 Lần", "Hàng Châu 2022")

  st.divider()

  # Thông tin chi tiết hồ sơ
  st.subheader("📋 Thông tin cơ bản")
  profile_cols = st.columns(3)
  with profile_cols[0]:
    st.markdown("**Tên thật:** Lee Sang-hyeok (이상혁)")
    st.markdown("**Ngày sinh:** 07/05/1996")
    st.markdown("**Quốc tịch:** Hàn Quốc 🇰🇷")
  with profile_cols[1]:
    st.markdown("**Đội tuyển:** T1 (2013 - nay)")
    st.markdown("**Vị trí:** Đường giữa (Mid Laner)")

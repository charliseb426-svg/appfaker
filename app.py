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


def svg_placeholder(title: str, subtitle: str = "T1 | FAKER ARCHIVE", accent: str = "#e2012d") -> str:
    return (
        "data:image/svg+xml;utf8,"
        f"<svg xmlns='http://www.w3.org/2000/svg' width='960' height='540' viewBox='0 0 960 540'>"
        f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'>"
        f"<stop offset='0%25' stop-color='%23111318'/><stop offset='100%25' stop-color='%2325070d'/></linearGradient></defs>"
        f"<rect width='960' height='540' fill='url(%23g)'/>"
        f"<rect x='24' y='24' width='912' height='492' rx='18' fill='none' stroke='{accent}' stroke-opacity='0.6' stroke-width='3'/>"
        f"<text x='64' y='110' fill='%23ffd700' font-family='Arial,sans-serif' font-size='26' font-weight='bold' letter-spacing='3'>{subtitle}</text>"
        f"<text x='64' y='285' fill='%23ffffff' font-family='Arial,sans-serif' font-size='64' font-weight='bold'>{title}</text>"
        f"<text x='64' y='355' fill='%23d1d5db' font-family='Arial,sans-serif' font-size='28'>5x Worlds • 10x LCK • 2x MSI • Hall of Legends</text>"
        f"</svg>"
    )


def render_image(local_rel: str, fallback_url: str, title: str, caption: str = "", width: int | None = None):
    local_path = BASE_DIR / local_rel
    if local_path.exists():
        if width:
            st.image(str(local_path), caption=caption, width=width)
        else:
            st.image(str(local_path), caption=caption, use_container_width=True)
        return

    placeholder = svg_placeholder(title)
    html_img = (
        f"<img src='{fallback_url}' "
        f"onerror=\"this.onerror=null;this.src='{placeholder}';\" "
        f"style='width:{width}px;max-width:100%;border-radius:10px;display:block;' alt='{title}'/>"
        if width
        else f"<img src='{fallback_url}' onerror=\"this.onerror=null;this.src='{placeholder}';\" style='width:100%;border-radius:10px;display:block;' alt='{title}'/>"
    )
    st.markdown(html_img, unsafe_allow_html=True)
    if caption:
        st.caption(caption)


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
    render_image(
        "images/t1_logo.png",
        "https://upload.wikimedia.org/wikipedia/en/thumb/f/f9/T1_logo.svg/1200px-T1_logo.svg.png",
        "T1 ESPORTS",
        width=130,
    )
    st.title("FAKER HUB")
    st.caption("Lee Sang-hyeok | The Unkillable Demon King")
    if not HAS_PLOTLY:
        st.warning("Đang dùng biểu đồ mặc định (kiểm tra requirements.txt & reboot).")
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
        render_image(
            "images/faker_2023.jpg",
            "https://img.youtube.com/vi/1a0X8l9X6kM/maxresdefault.jpg",
            "LEE SANG-HYEOK",
            caption="Faker — Biểu tượng LMHT",
        )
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
        if HAS_PLOTLY:
            fig = px.bar(opp, x="Đối thủ", y="Số lần thua Faker ở CK LCK", color="Số lần thua Faker ở CK LCK", color_continuous_scale="Reds")
            fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.bar_chart(opp.set_index("Đối thủ"))

elif menu == "⏳ Cột mốc & Dòng thời gian":
    st.title("⏳ Dòng Thời Gian Sự Nghiệp Huyền Thoại")
    milestones = [
        ("2013", "Khởi đầu & Đỉnh cao đầu tiên", "Ra mắt LCK, vô địch OGN Summer và CKTG 2013."),
        ("2014", "Mùa giải bất bại & Nốt trầm", "Vô địch OGN Winter (15-0), lỡ hẹn CKTG 2014."),
        ("2015 - 2016", "Triều đại SKT T1", "2 lần vô địch CKTG liên tiếp và MSI 2016."),
        ("2017", "Nước mắt tại Bắc Kinh", "Vô địch MSI 2017, á quân CKTG 2017."),
        ("2019 - 2020", "Tái thiết & Kỷ nguyên T1", "Đổi tên T1, thêm các chức vô địch LCK."),
        ("2022", "Đội hình ZOFGK", "Bất bại LCK Mùa Xuân, á quân CKTG 2022."),
        ("2023", "Sự trở lại của Quỷ Vương", "HCV Asian Games 2022 và CKTG 2023 tại Seoul."),
        ("2024", "Hall of Legends & Ngôi sao thứ 5", "Vinh danh Hall of Legends, vô địch EWC và CKTG 2024."),
    ]
    for year, title, desc in milestones:
        st.markdown(
            f'<div class="highlight-card"><h3><span class="t1-red">[{year}]</span> — {title}</h3><p>{desc}</p></div>',
            unsafe_allow_html=True,
        )

elif menu == "📊 Thống kê Tham dự giải":
    st.title("📊 Phân Tích Tỷ Lệ Tham Dự & Vô Địch")
    df_summary = load_tournaments_summary()
    col_chart, col_data = st.columns([2, 1])

    with col_chart:
        if HAS_PLOTLY:
            fig = go.Figure(data=[
                go.Bar(name="Số lần tham dự", x=df_summary["Giải đấu"], y=df_summary["Số lần tham dự"], marker_color="#4b5563"),
                go.Bar(name="Số lần vô địch", x=df_summary["Giải đấu"], y=df_summary["Số lần vô địch"], marker_color="#e2012d"),
                go.Bar(name="Số lần Á quân", x=df_summary["Giải đấu"], y=df_summary["Số lần Á quân"], marker_color="#ffd700"),
            ])
            fig.update_layout(barmode="group", plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font=dict(color="white"))
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.bar_chart(df_summary.set_index("Giải đấu"))

    with col_data:
        df_summary["Tỷ lệ VĐ (%)"] = (df_summary["Số lần vô địch"] / df_summary["Số lần tham dự"] * 100).round(1)
        st.dataframe(df_summary, hide_index=True, use_container_width=True)

elif menu == "🎬 Thư viện Highlights & Liên kết":
    st.title("🎬 Những Khoảnh Khắc Huyền Thoại (Highlights)")
    highlights = [
        ("Faker's Zed vs Ryu (OGN Summer 2013)", "Kinh điển nhất", "https://www.youtube.com/watch?v=ZPCFOCGux3M", "https://img.youtube.com/vi/ZPCFOCGux3M/hqdefault.jpg", "ZED VS RYU"),
        ("Faker's Azir vs Ruler (CKTG 2023)", "Pha cứu thua thế kỷ", "https://www.youtube.com/watch?v=1a0X8l9X6kM", "https://img.youtube.com/vi/1a0X8l9X6kM/hqdefault.jpg", "AZIR 2023"),
        ("Faker's Sylas & Galio (CKTG 2024 vs BLG)", "FMVP 2024", "https://www.youtube.com/results?search_query=Faker+vs+BLG+Game+4+5+Worlds+2024+highlights", "https://img.youtube.com/vi/1a0X8l9X6kM/hqdefault.jpg", "WORLDS 2024"),
        ("Hall of Legends - Faker", "Tài liệu chính thức", "https://www.youtube.com/results?search_query=Hall+of+Legends+Faker+documentary", "https://img.youtube.com/vi/ZPCFOCGux3M/hqdefault.jpg", "HALL OF LEGENDS"),
    ]
    for title, tag, link, img, short_title in highlights:
        col_thumb, col_text = st.columns([1, 2], gap="medium")
        with col_thumb:
            render_image("images/highlight.jpg", img, short_title)
        with col_text:
            st.markdown(
                f'<div class="highlight-card"><span>{tag}</span><h3>{title}</h3><a class="custom-link" href="{link}" target="_blank">▶ Xem Video trên YouTube →</a></div>',
                unsafe_allow_html=True,
            )

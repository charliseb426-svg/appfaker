from pathlib import Path
import os
import pandas as pd
import streamlit as st

try:
    import plotly.express as px
    import plotly.graph_objects as go
    HAS_PLOTLY = True
except ModuleNotFoundError:
    HAS_PLOTLY = False

try:
    from google import genai
    HAS_GENAI = True
except ModuleNotFoundError:
    HAS_GENAI = False

GEMINI_MODEL = "gemini-3.5-flash-lite"


def get_secret(name):
    """Lấy giá trị từ Streamlit Secrets hoặc biến môi trường."""
    try:
        return st.secrets[name]
    except Exception:
        return os.getenv(name, "")


def get_api_key():
    return get_secret("GOOGLE_API_KEY")


def get_ai_client():
    api_key = get_api_key()
    if not api_key or not HAS_GENAI:
        return None
    return genai.Client(api_key=api_key)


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


def get_logo_image() -> Path | None:
    for name in ["t1_logo.png", "t1.png", "images/t1_logo.png", "images/t1.png"]:
        p = BASE_DIR / name
        if p.exists():
            return p
    return None


def get_main_image() -> Path | None:
    excluded = {p.resolve() for p in [get_logo_image()] if p is not None}
    for name in ["image.png", "faker.jpg", "faker.png", "faker_2023.jpg", "images/image.png", "images/faker.jpg"]:
        p = BASE_DIR / name
        if p.exists() and p.resolve() not in excluded:
            return p
    for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp"):
        for p in sorted(BASE_DIR.glob(ext)):
            if p.resolve() not in excluded:
                return p
    return None


def show_faker_image(caption: str = "Faker — Biểu tượng LMHT"):
    img_path = get_main_image()
    if img_path is not None:
        st.image(str(img_path), caption=caption, use_container_width=True)
    else:
        st.info("Chưa tìm thấy file ảnh Faker trong thư mục gốc của repo.")


def ask_gemini(prompt: str, history: list[dict]) -> str:
    if not HAS_GENAI:
        return "Thiếu thư viện `google-genai`. Hãy kiểm tra `requirements.txt` và Reboot app."

    client = get_ai_client()
    if client is None:
        return "Chưa cấu hình `GOOGLE_API_KEY` trong Streamlit Secrets hoặc biến môi trường."

    system_instruction = (
        "Bạn là trợ lý am hiểu về tuyển thủ Liên Minh Huyền Thoại Faker (Lee Sang-hyeok) và đội T1. "
        "Trả lời ngắn gọn, chính xác bằng tiếng Việt. Thành tích chính: 5 lần vô địch CKTG (2013, 2015, 2016, 2023, 2024), "
        "10 lần vô địch LCK/OGN, 2 lần MSI (2016, 2017), 1 HCV Asian Games 2022, EWC 2024, Hall of Legends #1 (2024)."
    )
    contents = []
    for msg in history[-8:]:
        role = "user" if msg["role"] == "user" else "model"
        contents.append({"role": role, "parts": [{"text": msg["content"]}]})
    contents.append({"role": "user", "parts": [{"text": prompt}]})

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=contents,
        config={"system_instruction": system_instruction, "temperature": 0.6},
    )
    return response.text or "Không nhận được phản hồi từ Gemini."


def load_championships_data():
    rows = [
        (2013, "CKTG (Worlds)", "SKT T1 K", "Royal Club", "3 - 0", "Los Angeles, Mỹ", "Faker"),
        (2015, "CKTG (Worlds)", "SKT T1", "KOO Tigers", "3 - 1", "Berlin, Đức", "MaRin"),
        (2016, "MSI", "SKT T1", "CLG", "3 - 0", "Thượng Hải, Trung Quốc", "Faker"),
        (2016, "CKTG (Worlds)", "SKT T1", "Samsung Galaxy", "3 - 2", "Los Angeles, Mỹ", "Faker"),
        (2017, "MSI", "SKT T1", "G2 Esports", "3 - 1", "Rio de Janeiro, Brazil", "Wolf"),
        (2023, "CKTG (Worlds)", "T1", "Weibo Gaming", "3 - 0", "Seoul, Hàn Quốc", "Zeus"),
        (2024, "Esports World Cup", "T1", "Top Esports", "3 - 1", "Riyadh, Ả Rập Xê Út", "Faker"),
        (2024, "CKTG (Worlds)", "T1", "Bilibili Gaming", "3 - 2", "London, Anh", "Faker"),
    ]
    return pd.DataFrame(rows, columns=["Năm", "Giải đấu", "Đội tuyển", "Đối thủ chung kết", "Tỷ số", "Địa điểm", "MVP"])


def load_lck_data():
    rows = [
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
    return pd.DataFrame(rows, columns=["Năm", "Mùa giải", "Đối thủ", "Tỷ số"])


def load_tournaments_summary():
    return pd.DataFrame({
        "Giải đấu": ["LCK (Hàn Quốc)", "CKTG (Worlds)", "MSI", "Asian Games"],
        "Số lần tham dự": [24, 9, 7, 2],
        "Số lần vô địch": [10, 5, 2, 1],
        "Số lần Á quân": [5, 2, 2, 1],
    })


with st.sidebar:
    logo_path = get_logo_image()
    if logo_path is not None:
        st.image(str(logo_path), width=130)
    else:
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
            "🤖 Chatbot Faker (Gemini)",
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
        ("Faker's Zed vs Ryu (OGN Summer 2013)", "Kinh điển nhất", "https://www.youtube.com/watch?v=ZPCFOCGux3M"),
        ("Faker's Azir vs Ruler (CKTG 2023)", "Pha cứu thua thế kỷ", "https://www.youtube.com/watch?v=1a0X8l9X6kM"),
        ("Faker's Sylas & Galio (CKTG 2024 vs BLG)", "FMVP 2024", "https://www.youtube.com/results?search_query=Faker+vs+BLG+Game+4+5+Worlds+2024+highlights"),
        ("Hall of Legends - Faker", "Tài liệu chính thức", "https://www.youtube.com/results?search_query=Hall+of+Legends+Faker+documentary"),
    ]
    for title, tag, link in highlights:
        col_thumb, col_text = st.columns([1, 2], gap="medium")
        with col_thumb:
            show_faker_image(title)
        with col_text:
            st.markdown(
                f'<div class="highlight-card"><span>{tag}</span><h3>{title}</h3><a class="custom-link" href="{link}" target="_blank">▶ Xem Video trên YouTube →</a></div>',
                unsafe_allow_html=True,
            )

elif menu == "🤖 Chatbot Faker (Gemini)":
    st.title("🤖 Chatbot Hỏi Đáp Về Faker & T1")
    st.caption(f"Model: `{GEMINI_MODEL}` • Đọc key từ Streamlit Secrets `GOOGLE_API_KEY`")

    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = [
            {"role": "assistant", "content": "Xin chào! Bạn muốn hỏi gì về hành trình 5 CKTG, 10 LCK hay các pha xử lý của Faker?"}
        ]

    for msg in st.session_state.chat_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_prompt = st.chat_input("Nhập câu hỏi về Faker hoặc T1...")
    if user_prompt:
        st.session_state.chat_messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        with st.chat_message("assistant"):
            with st.spinner("Đang suy nghĩ..."):
                try:
                    reply = ask_gemini(user_prompt, st.session_state.chat_messages[:-1])
                except Exception as exc:
                    reply = f"Lỗi gọi Gemini API: {exc}"
            st.markdown(reply)
        st.session_state.chat_messages.append({"role": "assistant", "content": reply})

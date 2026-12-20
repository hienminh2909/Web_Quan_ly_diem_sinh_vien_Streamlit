import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st


# THÔNG TIN NGƯỜI TẠO ỨNG DỤNG 

AUTHOR_NAME = "Nguyễn Thị Minh Hằng"
AUTHOR_MSSV = "049308010750"


# CẤU HÌNH TRANG & CSS GIAO DIỆN 
st.set_page_config(
    page_title="Quản Lý Điểm Sinh Viên",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif;
        color: #0F172A;
    }

    /* Nền tổng thể */
    .stApp {
        background:
            radial-gradient(circle at 12% 8%, rgba(59, 130, 246, 0.08) 0%, transparent 32%),
            radial-gradient(circle at 88% 12%, rgba(99, 102, 241, 0.08) 0%, transparent 30%),
            linear-gradient(180deg, #F1F5F9 0%, #F8FAFC 45%, #FFFFFF 100%);
    }

    .block-container {
        padding-top: 1.6rem;
        padding-bottom: 2.6rem;
        max-width: 1200px;
    }

    /* Ẩn khoảng thừa mặc định của Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* ===== HERO BANNER ===== */
    .hero-banner {
        background: linear-gradient(135deg, #0B1120 0%, #1E3A8A 52%, #2563EB 100%);
        border-radius: 22px;
        padding: 2.1rem 2.5rem;
        color: #FFFFFF;
        box-shadow: 0 18px 42px rgba(30, 58, 138, 0.24);
        margin-bottom: 1.8rem;
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.12);
    }
    .hero-banner::before {
        content: "";
        position: absolute;
        top: -70px;
        right: -50px;
        width: 280px;
        height: 280px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(96, 165, 250, 0.36) 0%, rgba(96, 165, 250, 0) 70%);
    }
    .hero-banner::after {
        content: "";
        position: absolute;
        bottom: -80px;
        left: 35%;
        width: 240px;
        height: 240px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(129, 140, 248, 0.25) 0%, rgba(129, 140, 248, 0) 70%);
    }
    .hero-top-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        background: rgba(255, 255, 255, 0.14);
        backdrop-filter: blur(8px);
        border: 1px solid rgba(255, 255, 255, 0.22);
        padding: 0.32rem 0.9rem;
        border-radius: 999px;
        font-size: 0.76rem;
        font-weight: 600;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-bottom: 0.85rem;
    }
    .hero-title {
        font-size: 2.35rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        margin: 0 0 0.5rem 0;
        line-height: 1.18;
        color: #FFFFFF;
    }
    .hero-subtitle {
        font-size: 0.97rem;
        color: rgba(255, 255, 255, 0.86);
        margin: 0 0 1.15rem 0;
        max-width: 760px;
        line-height: 1.55;
    }
    .hero-chips {
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
    }
    .hero-chip {
        background: rgba(15, 23, 42, 0.35);
        border: 1px solid rgba(255, 255, 255, 0.18);
        border-radius: 10px;
        padding: 0.36rem 0.82rem;
        font-size: 0.8rem;
        font-weight: 600;
        color: #E2E8F0;
    }

    /* ===== SECTION HEADERS ===== */
    .sec-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin: 1.8rem 0 0.95rem 0;
        padding-bottom: 0.55rem;
        border-bottom: 2px solid #E2E8F0;
    }
    .sec-head-left {
        display: flex;
        align-items: center;
        gap: 0.65rem;
    }
    .sec-num {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 28px;
        height: 28px;
        border-radius: 8px;
        background: linear-gradient(135deg, #2563EB, #4F46E5);
        color: #FFFFFF;
        font-size: 0.84rem;
        font-weight: 800;
        box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }
    .sec-title {
        font-size: 1.22rem;
        font-weight: 800;
        color: #0F172A;
        margin: 0;
    }
    .sec-tag {
        font-size: 0.78rem;
        font-weight: 600;
        color: #64748B;
        background: #F1F5F9;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
    }

    /* ===== KPI CARDS ===== */
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 18px;
        padding: 1.25rem 1.35rem;
        box-shadow: 0 6px 20px rgba(15, 23, 42, 0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        height: 100%;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 14px 28px rgba(15, 23, 42, 0.09);
    }
    .kpi-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 0.65rem;
    }
    .kpi-label {
        font-size: 0.78rem;
        font-weight: 700;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    .kpi-icon {
        width: 36px;
        height: 36px;
        border-radius: 10px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1.1rem;
    }
    .icon-blue  { background: #EFF6FF; color: #2563EB; }
    .icon-green { background: #ECFDF5; color: #059669; }
    .icon-rose  { background: #FEF2F2; color: #DC2626; }
    .icon-amber { background: #FFFBEB; color: #D97706; }

    .kpi-value {
        font-size: 2rem;
        font-weight: 800;
        color: #0F172A;
        line-height: 1.15;
        margin-bottom: 0.38rem;
    }
    .kpi-sub {
        font-size: 0.84rem;
        color: #475569;
        font-weight: 600;
    }
    .kpi-bar-bg {
        width: 100%;
        height: 6px;
        border-radius: 999px;
        background: #F1F5F9;
        margin-top: 0.65rem;
        overflow: hidden;
    }
    .kpi-bar-fill {
        height: 100%;
        border-radius: 999px;
    }

    /* ===== BADGES & AVATARS ===== */
    .badge {
        display: inline-block;
        padding: 0.26rem 0.78rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 700;
        white-space: nowrap;
    }
    .badge-gioi { background: #DCFCE7; color: #166534; border: 1px solid #86EFAC; }
    .badge-kha  { background: #DBEAFE; color: #1E40AF; border: 1px solid #93C5FD; }
    .badge-tb   { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; }
    .badge-yeu  { background: #FEE2E2; color: #991B1B; border: 1px solid #FCA5A5; }

    .avatar-sm {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 30px;
        height: 30px;
        border-radius: 50%;
        color: #FFFFFF;
        font-size: 0.78rem;
        font-weight: 800;
        margin-right: 0.6rem;
        flex-shrink: 0;
    }
    .avatar-lg {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 54px;
        height: 54px;
        border-radius: 16px;
        color: #FFFFFF;
        font-size: 1.3rem;
        font-weight: 800;
        box-shadow: 0 8px 18px rgba(15, 23, 42, 0.14);
        flex-shrink: 0;
    }

    /* ===== STYLED TABLE ===== */
    .table-wrap {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 18px;
        overflow: hidden;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
    }
    .vip-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.92rem;
    }
    .vip-table thead th {
        background: #0F172A;
        color: #F8FAFC;
        font-weight: 600;
        padding: 0.92rem 1rem;
        text-align: center;
        font-size: 0.83rem;
        letter-spacing: 0.02em;
    }
    .vip-table thead th:nth-child(2) {
        text-align: left;
    }
    .vip-table tbody td {
        padding: 0.8rem 1rem;
        border-bottom: 1px solid #F1F5F9;
        text-align: center;
        color: #1E293B;
        vertical-align: middle;
    }
    .vip-table tbody td:nth-child(2) {
        text-align: left;
        font-weight: 600;
        color: #0F172A;
    }
    .vip-table tbody tr:last-child td {
        border-bottom: none;
    }
    .vip-table tbody tr:hover {
        background-color: #F8FAFC;
    }
    .name-cell {
        display: flex;
        align-items: center;
    }
    .mini-bar-wrap {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.5rem;
    }
    .mini-bar-bg {
        width: 62px;
        height: 7px;
        background: #E2E8F0;
        border-radius: 999px;
        overflow: hidden;
    }
    .mini-bar-fill {
        height: 100%;
        border-radius: 999px;
    }
    .score-strong {
        font-weight: 800;
        color: #1D4ED8;
        min-width: 38px;
        text-align: right;
    }

    /* ===== STUDENT PROFILE CARD ===== */
    .profile-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 20px;
        padding: 1.55rem 1.7rem;
        box-shadow: 0 10px 28px rgba(15, 23, 42, 0.06);
        height: 100%;
    }
    .profile-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        flex-wrap: wrap;
        padding-bottom: 1.1rem;
        margin-bottom: 1.15rem;
        border-bottom: 1px solid #F1F5F9;
    }
    .profile-id {
        display: flex;
        align-items: center;
        gap: 0.95rem;
    }
    .profile-name {
        font-size: 1.42rem;
        font-weight: 800;
        color: #0F172A;
        margin: 0 0 0.2rem 0;
    }
    .profile-meta {
        font-size: 0.82rem;
        color: #64748B;
        font-weight: 500;
    }
    .score-grid {
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 0.65rem;
        margin-bottom: 1.1rem;
    }
    @media (max-width: 768px) {
        .score-grid {
            grid-template-columns: repeat(2, 1fr);
        }
    }
    .metric-tile {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 0.85rem 0.7rem;
        text-align: center;
    }
    .metric-tile-highlight {
        background: linear-gradient(180deg, #EFF6FF 0%, #DBEAFE 100%);
        border: 1px solid #93C5FD;
    }
    .metric-tile-label {
        font-size: 0.74rem;
        font-weight: 700;
        color: #64748B;
        text-transform: uppercase;
        margin-bottom: 0.3rem;
    }
    .metric-tile-val {
        font-size: 1.35rem;
        font-weight: 800;
        color: #0F172A;
        line-height: 1.2;
    }
    .metric-tile-sub {
        font-size: 0.72rem;
        color: #64748B;
        margin-top: 0.22rem;
    }
    .formula-bar {
        background: #F8FAFC;
        border: 1px dashed #CBD5E1;
        border-radius: 12px;
        padding: 0.72rem 1rem;
        font-size: 0.84rem;
        color: #334155;
        display: flex;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 0.5rem;
    }

    /* ===== CHART CONTAINER ===== */
    .chart-shell {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 18px;
        padding: 1.15rem 1.3rem 0.8rem 1.3rem;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
    }

    /* ===== FOOTER (CHỮ NHỎ ĐÚNG YÊU CẦU MỤC 4) ===== */
    .app-footer {
        margin-top: 2.8rem;
        padding: 1.15rem 1rem 0.4rem 1rem;
        border-top: 1px solid #E2E8F0;
        text-align: center;
        color: #64748B;
        font-size: 12px;
        line-height: 1.65;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# DỮ LIỆU 10 SINH VIÊN, TÍNH ĐIỂM TỔNG KẾT & XẾP LOẠI
# ==============================================================================
@st.cache_data
def load_student_data() -> pd.DataFrame:
    data = {
        "Họ và tên": [
            "Nguyễn Văn An",
            "Trần Thị Bình",
            "Lê Ngọc Chi",
            "Phạm Minh Dũng",
            "Hoàng Thu Hà",
            "Vũ Thị Lan",
            "Đặng Quang Minh",
            "Bùi Hải Nam",
            "Đỗ Hoàng Phúc",
            "Ngô Huyền Trang",
        ],
        "Chuyên cần": [9.0, 8.5, 7.5, 9.5, 8.0, 6.0, 9.0, 7.0, 8.5, 10.0],
        "Giữa kỳ":    [8.0, 8.0, 6.5, 9.0, 7.0, 4.5, 8.5, 6.5, 7.5, 9.5],
        "Cuối kỳ":    [7.5, 8.5, 6.0, 9.0, 7.0, 4.0, 8.5, 6.5, 7.5, 9.2],
    }
    df = pd.DataFrame(data)

    # Điểm tổng kết = 20% Chuyên cần + 30% Giữa kỳ + 50% Cuối kỳ
    df["Tong_ket"] = (
        0.20 * df["Chuyên cần"]
        + 0.30 * df["Giữa kỳ"]
        + 0.50 * df["Cuối kỳ"]
    ).round(2)

    def xep_loai(diem: float) -> str:
        if diem >= 8.5:
            return "Giỏi"
        elif diem >= 7.0:
            return "Khá"
        elif diem >= 5.0:
            return "Trung bình"
        else:
            return "Yếu"

    df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
    return df


COLOR_MAP = {
    "Giỏi": "#10B981",
    "Khá": "#2563EB",
    "Trung bình": "#F59E0B",
    "Yếu": "#EF4444",
}

BADGE_CLASS = {
    "Giỏi": "badge-gioi",
    "Khá": "badge-kha",
    "Trung bình": "badge-tb",
    "Yếu": "badge-yeu",
}


def render_badge(label: str) -> str:
    return f'<span class="badge {BADGE_CLASS.get(label, "badge-kha")}">{label}</span>'


def get_initial(full_name: str) -> str:
    parts = full_name.strip().split()
    return parts[-1][0].upper() if parts else "S"


def clean_html(raw: str) -> str:
    return "\n".join(line.strip() for line in raw.splitlines() if line.strip())


df = load_student_data()

# Thống kê lớp
avg_score = float(df["Tong_ket"].mean())
max_row = df.loc[df["Tong_ket"].idxmax()]
min_row = df.loc[df["Tong_ket"].idxmin()]
passed_count = int((df["Tong_ket"] >= 5.0).sum())
failed_count = len(df) - passed_count
total_students = len(df)
pass_rate = (passed_count / total_students) * 100

df_ranked = df.copy()
df_ranked["Hạng"] = df_ranked["Tong_ket"].rank(ascending=False, method="min").astype(int)

# ==============================================================================
# 1. TIÊU ĐỀ ỨNG DỤNG: QUẢN LÝ ĐIỂM SINH VIÊN
# ==============================================================================
st.markdown(
    f"""
    <div class="hero-banner">
        <div class="hero-top-pill">🎓 Project Thực Hành Python • Streamlit Dashboard</div>
        <h1 class="hero-title">QUẢN LÝ ĐIỂM SINH VIÊN</h1>
        <p class="hero-subtitle">
            Ứng dụng tổng hợp bảng điểm, thống kê kết quả học tập, tra cứu chi tiết từng sinh viên và trực quan hóa dữ liệu bằng Matplotlib.
        </p>
        <div class="hero-chips">
            <span class="hero-chip">👥 Tổng số: {total_students} sinh viên</span>
            <span class="hero-chip">🧮 Công thức: 20% CC + 30% GK + 50% CK</span>
            <span class="hero-chip">🎯 Chuẩn đạt: Tổng kết ≥ 5.0</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# 2. BẢNG ĐIỂM CỦA 10 SINH VIÊN
# ==============================================================================
st.markdown(
    """
    <div class="sec-head">
        <div class="sec-head-left">
            <span class="sec-num">1</span>
            <h2 class="sec-title">Bảng điểm của 10 sinh viên</h2>
        </div>
        <span class="sec-tag">Họ tên • Chuyên cần • Giữa kỳ • Cuối kỳ • Tổng kết • Xếp loại</span>
    </div>
    """,
    unsafe_allow_html=True,
)

f1, f2, f3, f4 = st.columns([2.2, 1.4, 1.5, 1.1])
with f1:
    search_text = st.text_input(
        "Tìm sinh viên",
        placeholder="🔍 Tìm theo họ tên sinh viên...",
        label_visibility="collapsed",
    )
with f2:
    rank_filter = st.selectbox(
        "Lọc xếp loại",
        options=["Tất cả xếp loại", "Giỏi", "Khá", "Trung bình", "Yếu"],
        label_visibility="collapsed",
    )
with f3:
    sort_option = st.selectbox(
        "Sắp xếp",
        options=["Thứ tự danh sách", "Tổng kết: Cao → Thấp", "Tổng kết: Thấp → Cao"],
        label_visibility="collapsed",
    )
with f4:
    csv_data = df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="⬇️ Xuất CSV",
        data=csv_data,
        file_name="bang_diem_sinh_vien.csv",
        mime="text/csv",
        use_container_width=True,
    )

view_df = df.copy()
if search_text.strip():
    view_df = view_df[
        view_df["Họ và tên"].str.contains(search_text.strip(), case=False, na=False)
    ]
if rank_filter != "Tất cả xếp loại":
    view_df = view_df[view_df["Xep_loai"] == rank_filter]

if sort_option == "Tổng kết: Cao → Thấp":
    view_df = view_df.sort_values("Tong_ket", ascending=False)
elif sort_option == "Tổng kết: Thấp → Cao":
    view_df = view_df.sort_values("Tong_ket", ascending=True)

if view_df.empty:
    st.info("Không có sinh viên nào khớp với bộ lọc hiện tại.")
else:
    rows_html = []
    for stt, (_, row) in enumerate(view_df.iterrows(), start=1):
        color = COLOR_MAP[row["Xep_loai"]]
        pct_bar = min(max(row["Tong_ket"] * 10, 0), 100)
        initial = get_initial(row["Họ và tên"])
        rows_html.append(
            f"""
            <tr>
                <td style="color:#64748B; font-weight:600;">{stt}</td>
                <td>
                    <div class="name-cell">
                        <span class="avatar-sm" style="background:{color};">{initial}</span>
                        <span>{row["Họ và tên"]}</span>
                    </div>
                </td>
                <td>{row["Chuyên cần"]:.1f}</td>
                <td>{row["Giữa kỳ"]:.1f}</td>
                <td>{row["Cuối kỳ"]:.1f}</td>
                <td>
                    <div class="mini-bar-wrap">
                        <div class="mini-bar-bg">
                            <div class="mini-bar-fill" style="width:{pct_bar:.0f}%; background:{color};"></div>
                        </div>
                        <span class="score-strong">{row["Tong_ket"]:.2f}</span>
                    </div>
                </td>
                <td>{render_badge(row["Xep_loai"])}</td>
            </tr>
            """
        )

    table_html = clean_html(
        f"""
        <div class="table-wrap">
            <table class="vip-table">
                <thead>
                    <tr>
                        <th>STT</th>
                        <th>Họ và tên</th>
                        <th>Chuyên cần (20%)</th>
                        <th>Giữa kỳ (30%)</th>
                        <th>Cuối kỳ (50%)</th>
                        <th>Tổng kết</th>
                        <th>Xếp loại</th>
                    </tr>
                </thead>
                <tbody>
                    {"".join(rows_html)}
                </tbody>
            </table>
        </div>
        """
    )
    st.markdown(table_html, unsafe_allow_html=True)

# ==============================================================================
# 3. THỐNG KÊ: ĐIỂM TRUNG BÌNH, CAO NHẤT, THẤP NHẤT, SỐ SINH VIÊN ĐẠT
# ==============================================================================
st.markdown(
    """
    <div class="sec-head">
        <div class="sec-head-left">
            <span class="sec-num">2</span>
            <h2 class="sec-title">Thống kê kết quả học tập của lớp</h2>
        </div>
        <span class="sec-tag">Trung bình lớp • Cao nhất • Thấp nhất • Sinh viên đạt</span>
    </div>
    """,
    unsafe_allow_html=True,
)

k1, k2, k3, k4 = st.columns(4, gap="medium")

with k1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-top">
                <span class="kpi-label">Điểm trung bình lớp</span>
                <span class="kpi-icon icon-blue">📐</span>
            </div>
            <div class="kpi-value">{avg_score:.2f}</div>
            <div class="kpi-sub">Thang điểm 10.00 ({total_students} SV)</div>
            <div class="kpi-bar-bg">
                <div class="kpi-bar-fill" style="width:{avg_score * 10:.0f}%; background:#2563EB;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k2:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-top">
                <span class="kpi-label">Tổng kết cao nhất</span>
                <span class="kpi-icon icon-green">🏆</span>
            </div>
            <div class="kpi-value" style="color:#059669;">{max_row["Tong_ket"]:.2f}</div>
            <div class="kpi-sub">{max_row["Họ và tên"]} • {max_row["Xep_loai"]}</div>
            <div class="kpi-bar-bg">
                <div class="kpi-bar-fill" style="width:{max_row["Tong_ket"] * 10:.0f}%; background:#10B981;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k3:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-top">
                <span class="kpi-label">Tổng kết thấp nhất</span>
                <span class="kpi-icon icon-rose">📉</span>
            </div>
            <div class="kpi-value" style="color:#DC2626;">{min_row["Tong_ket"]:.2f}</div>
            <div class="kpi-sub">{min_row["Họ và tên"]} • {min_row["Xep_loai"]}</div>
            <div class="kpi-bar-bg">
                <div class="kpi-bar-fill" style="width:{min_row["Tong_ket"] * 10:.0f}%; background:#EF4444;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k4:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-top">
                <span class="kpi-label">Số sinh viên đạt</span>
                <span class="kpi-icon icon-amber">✅</span>
            </div>
            <div class="kpi-value">{passed_count} / {total_students}</div>
            <div class="kpi-sub">Đạt: {pass_rate:.0f}% • Chưa đạt: {failed_count} SV</div>
            <div class="kpi-bar-bg">
                <div class="kpi-bar-fill" style="width:{pass_rate:.0f}%; background:#F59E0B;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ==============================================================================
# 4. DANH SÁCH XỔ XUỐNG (SELECTBOX) & CHI TIẾT SINH VIÊN ĐƯỢC CHỌN
# ==============================================================================
st.markdown(
    """
    <div class="sec-head">
        <div class="sec-head-left">
            <span class="sec-num">3</span>
            <h2 class="sec-title">Tra cứu chi tiết điểm sinh viên</h2>
        </div>
        <span class="sec-tag">Chọn sinh viên từ danh sách xổ xuống</span>
    </div>
    """,
    unsafe_allow_html=True,
)

selected_student = st.selectbox(
    "👤 Chọn một sinh viên để xem bảng điểm chi tiết:",
    options=df["Họ và tên"].tolist(),
    index=0,
)

sv = df_ranked[df_ranked["Họ và tên"] == selected_student].iloc[0]
sv_color = COLOR_MAP[sv["Xep_loai"]]
sv_initial = get_initial(sv["Họ và tên"])
sv_status_text = "Đạt chuẩn môn học ✅" if sv["Tong_ket"] >= 5.0 else "Chưa đạt (< 5.0) ❌"
diff_avg = sv["Tong_ket"] - avg_score
diff_label = f"+{diff_avg:.2f} so với TB lớp" if diff_avg >= 0 else f"{diff_avg:.2f} so với TB lớp"

left_col, right_col = st.columns([1.35, 1.0], gap="large")

with left_col:
    st.markdown(
        f"""
        <div class="profile-card">
            <div class="profile-header">
                <div class="profile-id">
                    <span class="avatar-lg" style="background:{sv_color};">{sv_initial}</span>
                    <div>
                        <h3 class="profile-name">{sv["Họ và tên"]}</h3>
                        <div class="profile-meta">Xếp hạng #{sv["Hạng"]}/{total_students} trong lớp • {sv_status_text}</div>
                    </div>
                </div>
                <div>{render_badge(sv["Xep_loai"])}</div>
            </div>
            <div class="score-grid">
                <div class="metric-tile">
                    <div class="metric-tile-label">Chuyên cần</div>
                    <div class="metric-tile-val">{sv["Chuyên cần"]:.1f}</div>
                    <div class="metric-tile-sub">Hệ số 20%</div>
                </div>
                <div class="metric-tile">
                    <div class="metric-tile-label">Giữa kỳ</div>
                    <div class="metric-tile-val">{sv["Giữa kỳ"]:.1f}</div>
                    <div class="metric-tile-sub">Hệ số 30%</div>
                </div>
                <div class="metric-tile">
                    <div class="metric-tile-label">Cuối kỳ</div>
                    <div class="metric-tile-val">{sv["Cuối kỳ"]:.1f}</div>
                    <div class="metric-tile-sub">Hệ số 50%</div>
                </div>
                <div class="metric-tile metric-tile-highlight">
                    <div class="metric-tile-label" style="color:#1E40AF;">Tổng kết</div>
                    <div class="metric-tile-val" style="color:#1D4ED8;">{sv["Tong_ket"]:.2f}</div>
                    <div class="metric-tile-sub" style="color:#2563EB; font-weight:600;">{diff_label}</div>
                </div>
                <div class="metric-tile">
                    <div class="metric-tile-label">Xếp loại</div>
                    <div style="margin-top:0.35rem;">{render_badge(sv["Xep_loai"])}</div>
                    <div class="metric-tile-sub" style="margin-top:0.35rem;">Học lực</div>
                </div>
            </div>
            <div class="formula-bar">
                <span><strong>Cách tính:</strong> 20% × {sv["Chuyên cần"]:.1f} + 30% × {sv["Giữa kỳ"]:.1f} + 50% × {sv["Cuối kỳ"]:.1f} = <strong>{sv["Tong_ket"]:.2f}</strong></span>
                <span><strong>TB lớp:</strong> {avg_score:.2f}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with right_col:
    st.markdown('<div class="chart-shell">', unsafe_allow_html=True)
    categories = ["Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết"]
    sv_vals = [sv["Chuyên cần"], sv["Giữa kỳ"], sv["Cuối kỳ"], sv["Tong_ket"]]
    avg_vals = [
        df["Chuyên cần"].mean(),
        df["Giữa kỳ"].mean(),
        df["Cuối kỳ"].mean(),
        avg_score,
    ]

    x = np.arange(len(categories))
    width = 0.36

    fig_cmp, ax_cmp = plt.subplots(figsize=(5.4, 3.15), dpi=150)
    fig_cmp.patch.set_facecolor("#FFFFFF")
    ax_cmp.set_facecolor("#FFFFFF")

    b1 = ax_cmp.bar(x - width / 2, sv_vals, width, label=sv["Họ và tên"].split()[-1], color=sv_color, zorder=3)
    b2 = ax_cmp.bar(x + width / 2, avg_vals, width, label="TB lớp", color="#CBD5E1", zorder=3)

    ax_cmp.set_ylim(0, 11.4)
    ax_cmp.set_xticks(x)
    ax_cmp.set_xticklabels(categories, fontsize=8.5, fontweight="bold", color="#334155")
    ax_cmp.set_ylabel("Điểm", fontsize=8.5, color="#475569")
    ax_cmp.set_title("So sánh với trung bình lớp", fontsize=10, fontweight="bold", color="#0F172A", pad=10)
    ax_cmp.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
    ax_cmp.spines["top"].set_visible(False)
    ax_cmp.spines["right"].set_visible(False)
    ax_cmp.spines["left"].set_color("#CBD5E1")
    ax_cmp.spines["bottom"].set_color("#CBD5E1")

    for bar in b1:
        h = bar.get_height()
        ax_cmp.text(bar.get_x() + bar.get_width() / 2, h + 0.2, f"{h:.2f}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#0F172A")
    for bar in b2:
        h = bar.get_height()
        ax_cmp.text(bar.get_x() + bar.get_width() / 2, h + 0.2, f"{h:.2f}", ha="center", va="bottom", fontsize=7.5, color="#64748B")

    ax_cmp.legend(frameon=False, fontsize=8.2, loc="upper right")
    plt.tight_layout()
    st.pyplot(fig_cmp, use_container_width=True)
    plt.close(fig_cmp)
    st.markdown("</div>", unsafe_allow_html=True)

# ==============================================================================
# 5. BIỂU ĐỒ CỘT ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN (MATPLOTLIB)
# ==============================================================================
st.markdown(
    """
    <div class="sec-head">
        <div class="sec-head-left">
            <span class="sec-num">4</span>
            <h2 class="sec-title">Biểu đồ cột điểm tổng kết của 10 sinh viên</h2>
        </div>
        <span class="sec-tag">Trực quan hóa bằng Matplotlib</span>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_bar, tab_dist = st.tabs(["📊 Biểu đồ cột điểm tổng kết", "🍩 Thống kê phân bố xếp loại"])

with tab_bar:
    c_opt1, c_opt2 = st.columns([1.4, 1.4])
    with c_opt1:
        chart_type = st.radio(
            "Kiểu biểu đồ:",
            options=["Biểu đồ cột ngang (giống mẫu)", "Biểu đồ cột dọc"],
            horizontal=True,
        )
    with c_opt2:
        chart_order = st.radio(
            "Thứ tự hiển thị:",
            options=["Theo danh sách gốc", "Từ cao đến thấp"],
            horizontal=True,
        )

    chart_df = df.sort_values("Tong_ket", ascending=False).reset_index(drop=True) if chart_order == "Từ cao đến thấp" else df.copy()
    bar_colors = [COLOR_MAP[xl] for xl in chart_df["Xep_loai"]]
    legend_handles = [
        mpatches.Patch(color=COLOR_MAP[k], label=k) for k in ["Giỏi", "Khá", "Trung bình", "Yếu"]
    ] + [
        plt.Line2D([0], [0], color="#0F172A", linestyle="--", linewidth=1.6, label=f"TB lớp ({avg_score:.2f})")
    ]

    st.markdown('<div class="chart-shell">', unsafe_allow_html=True)
    if chart_type == "Biểu đồ cột ngang (giống mẫu)":
        fig, ax = plt.subplots(figsize=(10.6, 5.4), dpi=150)
        fig.patch.set_facecolor("#FFFFFF")
        ax.set_facecolor("#FFFFFF")

        y_pos = np.arange(len(chart_df))
        bars = ax.barh(y_pos, chart_df["Tong_ket"], color=bar_colors, height=0.62, zorder=3)
        ax.invert_yaxis()

        ax.set_yticks(y_pos)
        ax.set_yticklabels(chart_df["Họ và tên"], fontsize=9.8, fontweight="medium", color="#1E293B")
        ax.set_xlim(0, 10.9)
        ax.set_xlabel("Điểm tổng kết (Thang điểm 10)", fontsize=10, fontweight="bold", color="#334155", labelpad=8)
        ax.set_ylabel("Tên sinh viên", fontsize=10, fontweight="bold", color="#334155")
        ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN", fontsize=13.2, fontweight="bold", color="#0F172A", pad=14)

        ax.axvline(avg_score, color="#0F172A", linestyle="--", linewidth=1.6, alpha=0.8, zorder=4)

        for bar, score in zip(bars, chart_df["Tong_ket"]):
            ax.text(
                score + 0.14,
                bar.get_y() + bar.get_height() / 2,
                f"{score:.2f}",
                va="center",
                ha="left",
                fontsize=9.3,
                fontweight="bold",
                color="#0F172A",
            )

        ax.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#CBD5E1")
        ax.spines["bottom"].set_color("#CBD5E1")
        ax.legend(handles=legend_handles, frameon=False, ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.14), fontsize=9.2)

        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    else:
        fig, ax = plt.subplots(figsize=(10.6, 5.1), dpi=150)
        fig.patch.set_facecolor("#FFFFFF")
        ax.set_facecolor("#FFFFFF")

        short_names = [n.split()[-1] for n in chart_df["Họ và tên"]]
        x_pos = np.arange(len(chart_df))
        bars = ax.bar(x_pos, chart_df["Tong_ket"], color=bar_colors, width=0.58, zorder=3)

        ax.set_xticks(x_pos)
        ax.set_xticklabels(short_names, fontsize=9.8, fontweight="bold", color="#1E293B")
        ax.set_ylim(0, 11.0)
        ax.set_xlabel("Tên sinh viên", fontsize=10, fontweight="bold", color="#334155", labelpad=8)
        ax.set_ylabel("Điểm tổng kết (Thang điểm 10)", fontsize=10, fontweight="bold", color="#334155")
        ax.set_title("BIỂU ĐỒ CỘT ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN", fontsize=13.2, fontweight="bold", color="#0F172A", pad=14)

        ax.axhline(avg_score, color="#0F172A", linestyle="--", linewidth=1.6, alpha=0.8, zorder=4)

        for bar, score in zip(bars, chart_df["Tong_ket"]):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                score + 0.18,
                f"{score:.2f}",
                ha="center",
                va="bottom",
                fontsize=9.3,
                fontweight="bold",
                color="#0F172A",
            )

        ax.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#CBD5E1")
        ax.spines["bottom"].set_color("#CBD5E1")
        ax.legend(handles=legend_handles, frameon=False, ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.15), fontsize=9.2)

        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    st.markdown("</div>", unsafe_allow_html=True)

with tab_dist:
    order = ["Giỏi", "Khá", "Trung bình", "Yếu"]
    counts = [int((df["Xep_loai"] == k).sum()) for k in order]
    non_zero = [(k, c) for k, c in zip(order, counts) if c > 0]

    d_left, d_right = st.columns([1.15, 1.0], gap="large")
    with d_left:
        st.markdown('<div class="chart-shell">', unsafe_allow_html=True)
        fig_pie, ax_pie = plt.subplots(figsize=(5.5, 4.0), dpi=150)
        fig_pie.patch.set_facecolor("#FFFFFF")

        labels = [k for k, _ in non_zero]
        sizes = [c for _, c in non_zero]
        colors = [COLOR_MAP[k] for k in labels]

        wedges, texts, autotexts = ax_pie.pie(
            sizes,
            labels=labels,
            colors=colors,
            autopct=lambda pct: f"{pct:.0f}%\n({int(round(pct * total_students / 100))} SV)",
            startangle=140,
            pctdistance=0.73,
            wedgeprops={"width": 0.48, "edgecolor": "#FFFFFF", "linewidth": 2.5},
            textprops={"fontsize": 9.5, "color": "#0F172A", "fontweight": "bold"},
        )
        for at in autotexts:
            at.set_color("#FFFFFF")
            at.set_fontsize(8.4)
            at.set_fontweight("bold")

        ax_pie.text(0, 0.06, f"{total_students}", ha="center", va="center", fontsize=22, fontweight="bold", color="#0F172A")
        ax_pie.text(0, -0.16, "Sinh viên", ha="center", va="center", fontsize=9.5, color="#64748B")
        ax_pie.set_title("Tỷ lệ phân bố xếp loại học lực", fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)

        plt.tight_layout()
        st.pyplot(fig_pie, use_container_width=True)
        plt.close(fig_pie)
        st.markdown("</div>", unsafe_allow_html=True)

    with d_right:
        summary_rows = [
            ("Giỏi", "≥ 8.5", counts[0]),
            ("Khá", "7.0 – < 8.5", counts[1]),
            ("Trung bình", "5.0 – < 7.0", counts[2]),
            ("Yếu", "< 5.0", counts[3]),
        ]
        s_html = []
        for xl, rng, cnt in summary_rows:
            pct = (cnt / total_students) * 100
            s_html.append(
                f"""
                <tr>
                    <td>{render_badge(xl)}</td>
                    <td style="text-align:center;">{rng}</td>
                    <td style="text-align:center; font-weight:700;">{cnt} SV</td>
                    <td style="text-align:center; font-weight:600; color:#475569;">{pct:.0f}%</td>
                </tr>
                """
            )
        summary_table_html = clean_html(
            f"""
            <div class="table-wrap">
                <table class="vip-table">
                    <thead>
                        <tr>
                            <th style="text-align:center;">Xếp loại</th>
                            <th style="text-align:center;">Quy định điểm</th>
                            <th style="text-align:center;">Số lượng</th>
                            <th style="text-align:center;">Tỷ lệ</th>
                        </tr>
                    </thead>
                    <tbody>
                        {"".join(s_html)}
                    </tbody>
                </table>
            </div>
            """
        )
        st.markdown(summary_table_html, unsafe_allow_html=True)

# ==============================================================================
# 6. FOOTER: HỌ TÊN VÀ MSSV NGƯỜI TẠO ỨNG DỤNG 
# ==============================================================================
st.markdown(
    f"""
    <div class="app-footer">
        Web App Quản Lý Điểm Sinh Viên • Người tạo ứng dụng: <strong>{AUTHOR_NAME}</strong> — MSSV: <strong>{AUTHOR_MSSV}</strong>
    </div>
    """,
    unsafe_allow_html=True,
)

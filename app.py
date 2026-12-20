import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

# ==============================================================================
# THÔNG TIN NGƯỜI TẠO ỨNG DỤNG (Sửa lại Họ tên và MSSV của bạn tại đây)
# ==============================================================================
AUTHOR_NAME = "Nguyễn Thị Minh Hằng"
AUTHOR_MSSV = "049308010750"

# ==============================================================================
# CẤU HÌNH TRANG & HÀM HỖ TRỢ HTML AN TOÀN
# ==============================================================================
st.set_page_config(
    page_title="Quản Lý Điểm Sinh Viên • VIP Pro",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False


def clean_html(raw: str) -> str:
    """Loại bỏ khoảng trắng thụt lề để Markdown không bao giờ hiểu nhầm HTML thành khối code."""
    return "\n".join(line.strip() for line in raw.splitlines() if line.strip())


# ==============================================================================
# CSS GIAO DIỆN VIP PRO (MODERN SAAS / EDTECH ANALYTICS)
# ==============================================================================
st.markdown(
    clean_html(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800;900&display=swap');

        html, body, [class*="css"] {
            font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #0F172A;
        }

        .stApp {
            background:
                radial-gradient(circle at 8% 4%, rgba(37, 99, 235, 0.10) 0%, transparent 30%),
                radial-gradient(circle at 92% 8%, rgba(124, 58, 237, 0.10) 0%, transparent 28%),
                radial-gradient(circle at 50% 95%, rgba(14, 165, 233, 0.06) 0%, transparent 35%),
                linear-gradient(180deg, #EEF2FF 0%, #F8FAFC 38%, #FFFFFF 100%);
        }

        .block-container {
            padding-top: 1.4rem;
            padding-bottom: 2.8rem;
            max-width: 1220px;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}

        /* ===== TOP STATUS BAR ===== */
        .topbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.6rem;
            margin-bottom: 1rem;
            padding: 0.55rem 1rem;
            background: rgba(255, 255, 255, 0.78);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(226, 232, 240, 0.9);
            border-radius: 14px;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.03);
        }
        .topbar-brand {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.82rem;
            font-weight: 800;
            color: #1E293B;
            letter-spacing: 0.03em;
            text-transform: uppercase;
        }
        .topbar-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #10B981;
            box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.18);
            display: inline-block;
        }
        .topbar-right {
            display: flex;
            align-items: center;
            gap: 0.65rem;
            font-size: 0.78rem;
            font-weight: 600;
            color: #475569;
        }
        .topbar-pill {
            background: #EFF6FF;
            color: #1D4ED8;
            border: 1px solid #BFDBFE;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-weight: 700;
        }

        /* ===== HERO BANNER VIP PRO ===== */
        .hero-pro {
            background: linear-gradient(125deg, #090D1F 0%, #1E1B4B 38%, #1D4ED8 78%, #0284C7 100%);
            border-radius: 24px;
            padding: 2.2rem 2.5rem;
            color: #FFFFFF;
            box-shadow: 0 22px 48px rgba(29, 78, 216, 0.24);
            margin-bottom: 1.9rem;
            position: relative;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.14);
        }
        .hero-pro::before {
            content: "";
            position: absolute;
            top: -90px;
            right: -60px;
            width: 320px;
            height: 320px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(56, 189, 248, 0.35) 0%, rgba(56, 189, 248, 0) 70%);
        }
        .hero-pro::after {
            content: "";
            position: absolute;
            bottom: -100px;
            left: 28%;
            width: 280px;
            height: 280px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(167, 139, 250, 0.25) 0%, rgba(167, 139, 250, 0) 70%);
        }
        .hero-grid {
            display: grid;
            grid-template-columns: 1.55fr 1fr;
            gap: 1.6rem;
            align-items: center;
            position: relative;
            z-index: 2;
        }
        @media (max-width: 900px) {
            .hero-grid {
                grid-template-columns: 1fr;
            }
        }
        .hero-kicker {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            background: rgba(255, 255, 255, 0.14);
            border: 1px solid rgba(255, 255, 255, 0.22);
            padding: 0.32rem 0.9rem;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            margin-bottom: 0.9rem;
        }
        .hero-title {
            font-size: 2.45rem;
            font-weight: 900;
            letter-spacing: -0.025em;
            margin: 0 0 0.55rem 0;
            line-height: 1.15;
            color: #FFFFFF;
        }
        .hero-desc {
            font-size: 0.96rem;
            color: rgba(241, 245, 249, 0.88);
            margin: 0 0 1.2rem 0;
            line-height: 1.6;
        }
        .hero-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
        }
        .hero-tag {
            background: rgba(15, 23, 42, 0.38);
            border: 1px solid rgba(255, 255, 255, 0.16);
            border-radius: 10px;
            padding: 0.38rem 0.8rem;
            font-size: 0.79rem;
            font-weight: 600;
            color: #E2E8F0;
        }
        .hero-glass-panel {
            background: rgba(255, 255, 255, 0.10);
            backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.20);
            border-radius: 18px;
            padding: 1.15rem 1.25rem;
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 0.85rem;
        }
        .hero-mini-stat {
            background: rgba(15, 23, 42, 0.28);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 12px;
            padding: 0.75rem 0.85rem;
        }
        .hero-mini-label {
            font-size: 0.72rem;
            color: rgba(226, 232, 240, 0.82);
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        .hero-mini-val {
            font-size: 1.45rem;
            font-weight: 800;
            color: #FFFFFF;
            margin-top: 0.18rem;
            font-variant-numeric: tabular-nums;
        }

        /* ===== SECTION HEADERS ===== */
        .sec-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.6rem;
            margin: 1.9rem 0 1rem 0;
            padding-bottom: 0.6rem;
            border-bottom: 2px solid #E2E8F0;
        }
        .sec-left {
            display: flex;
            align-items: center;
            gap: 0.7rem;
        }
        .sec-badge {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 30px;
            height: 30px;
            border-radius: 10px;
            background: linear-gradient(135deg, #2563EB 0%, #4F46E5 100%);
            color: #FFFFFF;
            font-size: 0.88rem;
            font-weight: 800;
            box-shadow: 0 6px 14px rgba(37, 99, 235, 0.28);
        }
        .sec-title {
            font-size: 1.24rem;
            font-weight: 800;
            color: #0F172A;
            margin: 0;
            letter-spacing: -0.01em;
        }
        .sec-pill {
            font-size: 0.78rem;
            font-weight: 600;
            color: #475569;
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            padding: 0.28rem 0.78rem;
            border-radius: 999px;
        }

        /* ===== KPI CARDS ===== */
        .kpi-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 20px;
            padding: 1.3rem 1.4rem;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.045);
            transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
            height: 100%;
            position: relative;
            overflow: hidden;
        }
        .kpi-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 16px 32px rgba(15, 23, 42, 0.09);
            border-color: #CBD5E1;
        }
        .kpi-accent-blue  { border-top: 4px solid #2563EB; }
        .kpi-accent-green { border-top: 4px solid #10B981; }
        .kpi-accent-rose  { border-top: 4px solid #EF4444; }
        .kpi-accent-amber { border-top: 4px solid #F59E0B; }

        .kpi-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.7rem;
        }
        .kpi-label {
            font-size: 0.76rem;
            font-weight: 700;
            color: #64748B;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        .kpi-icon {
            width: 38px;
            height: 38px;
            border-radius: 12px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 1.12rem;
        }
        .ic-blue  { background: #EFF6FF; color: #2563EB; }
        .ic-green { background: #ECFDF5; color: #059669; }
        .ic-rose  { background: #FEF2F2; color: #DC2626; }
        .ic-amber { background: #FFFBEB; color: #D97706; }

        .kpi-val {
            font-size: 2.05rem;
            font-weight: 900;
            color: #0F172A;
            line-height: 1.12;
            margin-bottom: 0.4rem;
            font-variant-numeric: tabular-nums;
        }
        .kpi-sub {
            font-size: 0.84rem;
            color: #475569;
            font-weight: 600;
        }
        .kpi-track {
            width: 100%;
            height: 7px;
            border-radius: 999px;
            background: #F1F5F9;
            margin-top: 0.75rem;
            overflow: hidden;
        }
        .kpi-fill {
            height: 100%;
            border-radius: 999px;
        }

        /* ===== BADGES & AVATARS ===== */
        .badge {
            display: inline-flex;
            align-items: center;
            gap: 0.3rem;
            padding: 0.26rem 0.78rem;
            border-radius: 999px;
            font-size: 0.79rem;
            font-weight: 700;
            white-space: nowrap;
        }
        .badge-gioi { background: #DCFCE7; color: #166534; border: 1px solid #86EFAC; }
        .badge-kha  { background: #DBEAFE; color: #1E40AF; border: 1px solid #93C5FD; }
        .badge-tb   { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; }
        .badge-yeu  { background: #FEE2E2; color: #991B1B; border: 1px solid #FCA5A5; }
        .badge-pass { background: #ECFDF5; color: #047857; border: 1px solid #A7F3D0; }
        .badge-fail { background: #FEF2F2; color: #B91C1C; border: 1px solid #FECACA; }

        .avatar-sm {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 32px;
            height: 32px;
            border-radius: 10px;
            color: #FFFFFF;
            font-size: 0.8rem;
            font-weight: 800;
            margin-right: 0.65rem;
            flex-shrink: 0;
            box-shadow: 0 4px 10px rgba(15, 23, 42, 0.12);
        }
        .avatar-lg {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 58px;
            height: 58px;
            border-radius: 18px;
            color: #FFFFFF;
            font-size: 1.4rem;
            font-weight: 900;
            box-shadow: 0 10px 22px rgba(15, 23, 42, 0.18);
            flex-shrink: 0;
        }

        /* ===== PRO TABLE ===== */
        .table-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.055);
        }
        .pro-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 0.92rem;
            font-variant-numeric: tabular-nums;
        }
        .pro-table thead th {
            background: linear-gradient(90deg, #0F172A 0%, #1E293B 100%);
            color: #F8FAFC;
            font-weight: 700;
            padding: 0.95rem 1rem;
            text-align: center;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        .pro-table thead th:nth-child(2) {
            text-align: left;
        }
        .pro-table tbody td {
            padding: 0.84rem 1rem;
            border-bottom: 1px solid #F1F5F9;
            text-align: center;
            color: #334155;
            vertical-align: middle;
        }
        .pro-table tbody td:nth-child(2) {
            text-align: left;
            font-weight: 700;
            color: #0F172A;
        }
        .pro-table tbody tr:last-child td {
            border-bottom: none;
        }
        .pro-table tbody tr:hover {
            background-color: #F8FAFC;
        }
        .name-wrap {
            display: flex;
            align-items: center;
        }
        .score-bar-wrap {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 0.55rem;
        }
        .score-bar-bg {
            width: 68px;
            height: 7px;
            background: #E2E8F0;
            border-radius: 999px;
            overflow: hidden;
        }
        .score-bar-fill {
            height: 100%;
            border-radius: 999px;
        }
        .score-pill {
            font-weight: 800;
            color: #1D4ED8;
            background: #EFF6FF;
            border: 1px solid #BFDBFE;
            padding: 0.16rem 0.52rem;
            border-radius: 8px;
            min-width: 48px;
            text-align: center;
        }

        /* ===== STUDENT PROFILE CARD ===== */
        .profile-pro {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 22px;
            padding: 1.6rem 1.75rem;
            box-shadow: 0 12px 32px rgba(15, 23, 42, 0.06);
            height: 100%;
        }
        .profile-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
            flex-wrap: wrap;
            padding-bottom: 1.15rem;
            margin-bottom: 1.2rem;
            border-bottom: 1px solid #F1F5F9;
        }
        .profile-who {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        .profile-name {
            font-size: 1.48rem;
            font-weight: 900;
            color: #0F172A;
            margin: 0 0 0.22rem 0;
        }
        .profile-meta {
            font-size: 0.83rem;
            color: #64748B;
            font-weight: 600;
        }
        .tile-grid {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 0.7rem;
            margin-bottom: 1.15rem;
        }
        @media (max-width: 820px) {
            .tile-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }
        .tile-box {
            background: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-radius: 15px;
            padding: 0.9rem 0.7rem;
            text-align: center;
        }
        .tile-box-main {
            background: linear-gradient(180deg, #EFF6FF 0%, #DBEAFE 100%);
            border: 1px solid #93C5FD;
        }
        .tile-lbl {
            font-size: 0.72rem;
            font-weight: 700;
            color: #64748B;
            text-transform: uppercase;
            letter-spacing: 0.03em;
            margin-bottom: 0.35rem;
        }
        .tile-num {
            font-size: 1.42rem;
            font-weight: 900;
            color: #0F172A;
            line-height: 1.15;
            font-variant-numeric: tabular-nums;
        }
        .tile-sub {
            font-size: 0.72rem;
            color: #64748B;
            margin-top: 0.25rem;
            font-weight: 600;
        }
        .tile-mini-bar {
            width: 100%;
            height: 5px;
            background: #E2E8F0;
            border-radius: 999px;
            margin-top: 0.45rem;
            overflow: hidden;
        }
        .tile-mini-fill {
            height: 100%;
            border-radius: 999px;
        }
        .formula-strip {
            background: linear-gradient(90deg, #F8FAFC 0%, #EFF6FF 100%);
            border: 1px dashed #93C5FD;
            border-radius: 14px;
            padding: 0.8rem 1.05rem;
            font-size: 0.84rem;
            color: #1E293B;
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.6rem;
        }

        /* ===== CHART CARD ===== */
        .chart-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 20px;
            padding: 1.2rem 1.35rem 0.85rem 1.35rem;
            box-shadow: 0 10px 28px rgba(15, 23, 42, 0.055);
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
        """
    ),
    unsafe_allow_html=True,
)


# ==============================================================================
# DỮ LIỆU 10 SINH VIÊN, TÍNH ĐIỂM TỔNG KẾT & XẾP LOẠI (CHÍNH XÁC 100%)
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

    # Điểm tổng kết = 20% × Chuyên cần + 30% × Giữa kỳ + 50% × Cuối kỳ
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

GRADIENT_MAP = {
    "Giỏi": "linear-gradient(135deg, #10B981, #059669)",
    "Khá": "linear-gradient(135deg, #3B82F6, #1D4ED8)",
    "Trung bình": "linear-gradient(135deg, #F59E0B, #D97706)",
    "Yếu": "linear-gradient(135deg, #EF4444, #DC2626)",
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


def get_mid_last_name(full_name: str, all_names: list[str] | None = None) -> str:
    """Trả về Tên lót + Tên (2 từ cuối) để tránh trùng tên; nếu vẫn trùng thì dùng họ tên đầy đủ."""
    parts = full_name.strip().split()
    short = " ".join(parts[-2:]) if len(parts) >= 2 else full_name.strip()
    if all_names:
        same_count = sum(
            1 for n in all_names
            if (" ".join(n.strip().split()[-2:]) if len(n.strip().split()) >= 2 else n.strip()) == short
        )
        if same_count > 1:
            return full_name.strip()
    return short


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
# SIDEBAR THÔNG TIN NHANH (GỌN GÀNG, TÙY CHỌN MỞ)
# ==============================================================================
with st.sidebar:
    st.markdown("### 🎓 Thông tin học phần")
    st.markdown(
        """
        **Công thức tính điểm tổng kết:**
        - Chuyên cần: **20%**
        - Giữa kỳ: **30%**
        - Cuối kỳ: **50%**

        **Thang xếp loại học lực:**
        - `≥ 8.5`: **Giỏi**
        - `7.0 – < 8.5`: **Khá**
        - `5.0 – < 7.0`: **Trung bình**
        - `< 5.0`: **Yếu**

        **Điều kiện đạt:** `Tổng kết ≥ 5.0`
        """
    )
    st.divider()
    st.caption(f"Người thực hiện: {AUTHOR_NAME} ({AUTHOR_MSSV})")

# ==============================================================================
# TOP BAR & HERO BANNER (TIÊU ĐỀ: QUẢN LÝ ĐIỂM SINH VIÊN)
# ==============================================================================
st.markdown(
    clean_html(
        f"""
        <div class="topbar">
            <div class="topbar-brand">
                <span class="topbar-dot"></span>
                <span>Academic Analytics Pro • Python &amp; Streamlit</span>
            </div>
            <div class="topbar-right">
                <span>Dữ liệu chuẩn: 10 sinh viên</span>
                <span class="topbar-pill">TB lớp: {avg_score:.2f}</span>
            </div>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

st.markdown(
    clean_html(
        f"""
        <div class="hero-pro">
            <div class="hero-grid">
                <div>
                    <div class="hero-kicker"> Project Thực Hành Python • Web App Streamlit</div>
                    <h1 class="hero-title">QUẢN LÝ ĐIỂM SINH VIÊN</h1>
                    <p class="hero-desc">
                        Bảng điều khiển tổng hợp điểm số, tự động tính điểm tổng kết, xếp loại học lực, thống kê toàn lớp, tra cứu hồ sơ từng sinh viên và trực quan hóa dữ liệu bằng Matplotlib.
                    </p>
                    <div class="hero-tags">
                        <span class="hero-tag">👥 {total_students} Sinh viên</span>
                        <span class="hero-tag">🧮 20% CC + 30% GK + 50% CK</span>
                        <span class="hero-tag">🎯 Chuẩn đạt ≥ 5.0</span>
                    </div>
                </div>
                <div class="hero-glass-panel">
                    <div class="hero-mini-stat">
                        <div class="hero-mini-label">Trung bình lớp</div>
                        <div class="hero-mini-val">{avg_score:.2f}</div>
                    </div>
                    <div class="hero-mini-stat">
                        <div class="hero-mini-label">Tỷ lệ đạt</div>
                        <div class="hero-mini-val">{pass_rate:.0f}%</div>
                    </div>
                    <div class="hero-mini-stat">
                        <div class="hero-mini-label">Cao nhất</div>
                        <div class="hero-mini-val">{max_row["Tong_ket"]:.2f}</div>
                    </div>
                    <div class="hero-mini-stat">
                        <div class="hero-mini-label">Thấp nhất</div>
                        <div class="hero-mini-val">{min_row["Tong_ket"]:.2f}</div>
                    </div>
                </div>
            </div>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

# ==============================================================================
# MỤC 1: BẢNG ĐIỂM CỦA 10 SINH VIÊN
# ==============================================================================
st.markdown(
    clean_html(
        """
        <div class="sec-header">
            <div class="sec-left">
                <span class="sec-badge">1</span>
                <h2 class="sec-title">Bảng điểm của 10 sinh viên</h2>
            </div>
            <span class="sec-pill">Họ tên • Chuyên cần • Giữa kỳ • Cuối kỳ • Tổng kết • Xếp loại</span>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

f1, f2, f3, f4 = st.columns([2.2, 1.35, 1.5, 1.05])
with f1:
    search_text = st.text_input(
        "Tìm sinh viên",
        placeholder=" Nhập họ tên sinh viên để tìm nhanh...",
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

view_df = df_ranked.copy()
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
    st.info("Không tìm thấy sinh viên nào khớp với điều kiện lọc hiện tại.")
else:
    rows_html = []
    for stt, (_, row) in enumerate(view_df.iterrows(), start=1):
        color = COLOR_MAP[row["Xep_loai"]]
        grad = GRADIENT_MAP[row["Xep_loai"]]
        pct_bar = min(max(row["Tong_ket"] * 10, 0), 100)
        initial = get_initial(row["Họ và tên"])
        status_badge = (
            '<span class="badge badge-pass">Đạt</span>'
            if row["Tong_ket"] >= 5.0
            else '<span class="badge badge-fail">Chưa đạt</span>'
        )
        medal = " 🥇" if row["Hạng"] == 1 else (" 🥈" if row["Hạng"] == 2 else (" 🥉" if row["Hạng"] == 3 else ""))
        rows_html.append(
            f'<tr>'
            f'<td style="color:#64748B;font-weight:700;">{stt}</td>'
            f'<td><div class="name-wrap"><span class="avatar-sm" style="background:{grad};">{initial}</span><span>{row["Họ và tên"]}{medal}</span></div></td>'
            f'<td>{row["Chuyên cần"]:.1f}</td>'
            f'<td>{row["Giữa kỳ"]:.1f}</td>'
            f'<td>{row["Cuối kỳ"]:.1f}</td>'
            f'<td><div class="score-bar-wrap"><div class="score-bar-bg"><div class="score-bar-fill" style="width:{pct_bar:.0f}%;background:{color};"></div></div><span class="score-pill">{row["Tong_ket"]:.2f}</span></div></td>'
            f'<td>{render_badge(row["Xep_loai"])}</td>'
            f'<td>{status_badge}</td>'
            f'</tr>'
        )

    table_html = clean_html(
        f"""
        <div class="table-card">
            <table class="pro-table">
                <thead>
                    <tr>
                        <th>STT</th>
                        <th>Họ và tên</th>
                        <th>Chuyên cần (20%)</th>
                        <th>Giữa kỳ (30%)</th>
                        <th>Cuối kỳ (50%)</th>
                        <th>Tổng kết</th>
                        <th>Xếp loại</th>
                        <th>Trạng thái</th>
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
# MỤC 2: THỐNG KÊ (TRUNG BÌNH LỚP, CAO NHẤT, THẤP NHẤT, SỐ SINH VIÊN ĐẠT)
# ==============================================================================
st.markdown(
    clean_html(
        """
        <div class="sec-header">
            <div class="sec-left">
                <span class="sec-badge">2</span>
                <h2 class="sec-title">Thống kê kết quả học tập của lớp</h2>
            </div>
            <span class="sec-pill">Điểm TB lớp • Cao nhất • Thấp nhất • Sinh viên đạt</span>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

k1, k2, k3, k4 = st.columns(4, gap="medium")

with k1:
    st.markdown(
        clean_html(
            f"""
            <div class="kpi-card kpi-accent-blue">
                <div class="kpi-top">
                    <span class="kpi-label">Điểm trung bình lớp</span>
                    <span class="kpi-icon ic-blue">📐</span>
                </div>
                <div class="kpi-val">{avg_score:.2f}</div>
                <div class="kpi-sub">Thang điểm 10.00 • {total_students} sinh viên</div>
                <div class="kpi-track">
                    <div class="kpi-fill" style="width:{avg_score * 10:.0f}%;background:linear-gradient(90deg,#2563EB,#38BDF8);"></div>
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

with k2:
    st.markdown(
        clean_html(
            f"""
            <div class="kpi-card kpi-accent-green">
                <div class="kpi-top">
                    <span class="kpi-label">Tổng kết cao nhất</span>
                    <span class="kpi-icon ic-green">🏆</span>
                </div>
                <div class="kpi-val" style="color:#059669;">{max_row["Tong_ket"]:.2f}</div>
                <div class="kpi-sub">{max_row["Họ và tên"]} ({max_row["Xep_loai"]})</div>
                <div class="kpi-track">
                    <div class="kpi-fill" style="width:{max_row["Tong_ket"] * 10:.0f}%;background:linear-gradient(90deg,#10B981,#34D399);"></div>
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

with k3:
    st.markdown(
        clean_html(
            f"""
            <div class="kpi-card kpi-accent-rose">
                <div class="kpi-top">
                    <span class="kpi-label">Tổng kết thấp nhất</span>
                    <span class="kpi-icon ic-rose">📉</span>
                </div>
                <div class="kpi-val" style="color:#DC2626;">{min_row["Tong_ket"]:.2f}</div>
                <div class="kpi-sub">{min_row["Họ và tên"]} ({min_row["Xep_loai"]})</div>
                <div class="kpi-track">
                    <div class="kpi-fill" style="width:{min_row["Tong_ket"] * 10:.0f}%;background:linear-gradient(90deg,#EF4444,#FB7185);"></div>
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

with k4:
    st.markdown(
        clean_html(
            f"""
            <div class="kpi-card kpi-accent-amber">
                <div class="kpi-top">
                    <span class="kpi-label">Số sinh viên đạt (≥ 5.0)</span>
                    <span class="kpi-icon ic-amber">✅</span>
                </div>
                <div class="kpi-val">{passed_count} / {total_students}</div>
                <div class="kpi-sub">Đạt: {pass_rate:.0f}% • Chưa đạt: {failed_count} SV</div>
                <div class="kpi-track">
                    <div class="kpi-fill" style="width:{pass_rate:.0f}%;background:linear-gradient(90deg,#F59E0B,#FBBF24);"></div>
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

# ==============================================================================
# MỤC 3: DANH SÁCH XỔ XUỐNG (SELECTBOX) & CHI TIẾT SINH VIÊN
# ==============================================================================
st.markdown(
    clean_html(
        """
        <div class="sec-header">
            <div class="sec-left">
                <span class="sec-badge">3</span>
                <h2 class="sec-title">Tra cứu chi tiết điểm sinh viên</h2>
            </div>
            <span class="sec-pill"> Chuyên cần • Giữa kỳ • Cuối kỳ • Tổng kết • Xếp loại</span>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

selected_student = st.selectbox(
    "👤 Chọn một sinh viên từ danh sách xổ xuống:",
    options=df["Họ và tên"].tolist(),
    index=0,
)

sv = df_ranked[df_ranked["Họ và tên"] == selected_student].iloc[0]
sv_color = COLOR_MAP[sv["Xep_loai"]]
sv_grad = GRADIENT_MAP[sv["Xep_loai"]]
sv_initial = get_initial(sv["Họ và tên"])
sv_pass_badge = (
    '<span class="badge badge-pass">✅ Đạt môn</span>'
    if sv["Tong_ket"] >= 5.0
    else '<span class="badge badge-fail">❌ Chưa đạt</span>'
)
diff_avg = sv["Tong_ket"] - avg_score
diff_label = f"+{diff_avg:.2f} so với TB lớp" if diff_avg >= 0 else f"{diff_avg:.2f} so với TB lớp"

left_col, right_col = st.columns([1.38, 1.0], gap="large")

with left_col:
    st.markdown(
        clean_html(
            f"""
            <div class="profile-pro">
                <div class="profile-top">
                    <div class="profile-who">
                        <span class="avatar-lg" style="background:{sv_grad};">{sv_initial}</span>
                        <div>
                            <h3 class="profile-name">{sv["Họ và tên"]}</h3>
                            <div class="profile-meta">Xếp hạng #{sv["Hạng"]}/{total_students} toàn lớp • TB lớp: {avg_score:.2f}</div>
                        </div>
                    </div>
                    <div style="display:flex;gap:0.45rem;flex-wrap:wrap;">
                        {render_badge(sv["Xep_loai"])}
                        {sv_pass_badge}
                    </div>
                </div>
                <div class="tile-grid">
                    <div class="tile-box">
                        <div class="tile-lbl">Chuyên cần</div>
                        <div class="tile-num">{sv["Chuyên cần"]:.1f}</div>
                        <div class="tile-sub">Trọng số 20%</div>
                        <div class="tile-mini-bar"><div class="tile-mini-fill" style="width:{sv["Chuyên cần"]*10:.0f}%;background:#3B82F6;"></div></div>
                    </div>
                    <div class="tile-box">
                        <div class="tile-lbl">Giữa kỳ</div>
                        <div class="tile-num">{sv["Giữa kỳ"]:.1f}</div>
                        <div class="tile-sub">Trọng số 30%</div>
                        <div class="tile-mini-bar"><div class="tile-mini-fill" style="width:{sv["Giữa kỳ"]*10:.0f}%;background:#6366F1;"></div></div>
                    </div>
                    <div class="tile-box">
                        <div class="tile-lbl">Cuối kỳ</div>
                        <div class="tile-num">{sv["Cuối kỳ"]:.1f}</div>
                        <div class="tile-sub">Trọng số 50%</div>
                        <div class="tile-mini-bar"><div class="tile-mini-fill" style="width:{sv["Cuối kỳ"]*10:.0f}%;background:#0EA5E9;"></div></div>
                    </div>
                    <div class="tile-box tile-box-main">
                        <div class="tile-lbl" style="color:#1E40AF;">Tổng kết</div>
                        <div class="tile-num" style="color:#1D4ED8;">{sv["Tong_ket"]:.2f}</div>
                        <div class="tile-sub" style="color:#2563EB;">{diff_label}</div>
                        <div class="tile-mini-bar"><div class="tile-mini-fill" style="width:{sv["Tong_ket"]*10:.0f}%;background:{sv_color};"></div></div>
                    </div>
                    <div class="tile-box">
                        <div class="tile-lbl">Xếp loại</div>
                        <div style="margin:0.42rem 0 0.35rem 0;">{render_badge(sv["Xep_loai"])}</div>
                        <div class="tile-sub">Học lực</div>
                    </div>
                </div>
                <div class="formula-strip">
                    <span><strong>Công thức:</strong> 20% × {sv["Chuyên cần"]:.1f} + 30% × {sv["Giữa kỳ"]:.1f} + 50% × {sv["Cuối kỳ"]:.1f} = <strong>{sv["Tong_ket"]:.2f}</strong></span>
                    <span><strong>Chênh lệch TB lớp:</strong> {diff_label}</span>
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

with right_col:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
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

    fig_cmp, ax_cmp = plt.subplots(figsize=(5.5, 3.35), dpi=160)
    fig_cmp.patch.set_facecolor("#FFFFFF")
    ax_cmp.set_facecolor("#FAFCFF")

    sv_short_label = get_mid_last_name(sv["Họ và tên"], df["Họ và tên"].tolist())
    # Nền track 10 điểm nhẹ phía sau
    ax_cmp.bar(x - width / 2, [10] * len(categories), width, color="#F1F5F9", zorder=1)
    ax_cmp.bar(x + width / 2, [10] * len(categories), width, color="#F1F5F9", zorder=1)

    b1 = ax_cmp.bar(x - width / 2, sv_vals, width, label=sv_short_label, color=sv_color, edgecolor="#FFFFFF", linewidth=1.2, zorder=3)
    b2 = ax_cmp.bar(x + width / 2, avg_vals, width, label="TB lớp", color="#94A3B8", edgecolor="#FFFFFF", linewidth=1.2, zorder=3)

    ax_cmp.axhline(5.0, color="#EF4444", linestyle=":", linewidth=1.1, alpha=0.55, zorder=2)
    ax_cmp.set_ylim(0, 11.6)
    ax_cmp.set_xticks(x)
    ax_cmp.set_xticklabels(categories, fontsize=8.6, fontweight="bold", color="#1E293B")
    ax_cmp.set_ylabel("Điểm (Thang 10)", fontsize=8.6, fontweight="bold", color="#475569")
    ax_cmp.set_title(f"So sánh {sv_short_label} với trung bình lớp", fontsize=10, fontweight="bold", color="#0F172A", pad=10)
    ax_cmp.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
    ax_cmp.spines["top"].set_visible(False)
    ax_cmp.spines["right"].set_visible(False)
    ax_cmp.spines["left"].set_color("#CBD5E1")
    ax_cmp.spines["bottom"].set_color("#CBD5E1")

    for bar in b1:
        h = bar.get_height()
        ax_cmp.text(bar.get_x() + bar.get_width() / 2, h + 0.22, f"{h:.2f}", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#0F172A")
    for bar in b2:
        h = bar.get_height()
        ax_cmp.text(bar.get_x() + bar.get_width() / 2, h + 0.22, f"{h:.2f}", ha="center", va="bottom", fontsize=7.6, fontweight="semibold", color="#64748B")

    ax_cmp.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#E2E8F0", fontsize=8.2, loc="upper right")
    plt.tight_layout()
    st.pyplot(fig_cmp, use_container_width=True)
    plt.close(fig_cmp)
    st.markdown("</div>", unsafe_allow_html=True)

# ==============================================================================
# MỤC 4: BIỂU ĐỒ CỘT ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN (MATPLOTLIB)
# ==============================================================================
st.markdown(
    clean_html(
        """
        <div class="sec-header">
            <div class="sec-left">
                <span class="sec-badge">4</span>
                <h2 class="sec-title">Biểu đồ cột điểm tổng kết của 10 sinh viên</h2>
            </div>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

tab_bar, tab_dist, tab_comp = st.tabs([
    "📊 Biểu đồ cột điểm tổng kết (10 SV)",
    "🍩 Phân bố xếp loại học lực",
    "📈 Điểm trung bình từng cột điểm",
])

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

    chart_df = (
        df.sort_values("Tong_ket", ascending=False).reset_index(drop=True)
        if chart_order == "Từ cao đến thấp"
        else df.copy()
    )
    bar_colors = [COLOR_MAP[xl] for xl in chart_df["Xep_loai"]]
    legend_handles = [
        mpatches.Patch(color=COLOR_MAP[k], label=k) for k in ["Giỏi", "Khá", "Trung bình", "Yếu"]
    ] + [
        plt.Line2D([0], [0], color="#0F172A", linestyle="--", linewidth=1.8, label=f"TB lớp ({avg_score:.2f})"),
        plt.Line2D([0], [0], color="#DC2626", linestyle=":", linewidth=1.5, label="Ngưỡng đạt (5.0)"),
    ]

    all_names_list = chart_df["Họ và tên"].tolist()
    mid_last_names = [get_mid_last_name(n, all_names_list) for n in all_names_list]

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    if chart_type == "Biểu đồ cột ngang (giống mẫu)":
        fig, ax = plt.subplots(figsize=(10.8, 5.85), dpi=160)
        fig.patch.set_facecolor("#FFFFFF")
        ax.set_facecolor("#FAFCFF")

        y_pos = np.arange(len(chart_df))
        # Thanh nền mờ (thang 10) tạo hiệu ứng dashboard hiện đại
        ax.barh(y_pos, [10.0] * len(chart_df), color="#EEF2F7", height=0.64, zorder=1)
        # Vùng chuẩn đạt >= 5.0 dịu nhẹ
        ax.axvspan(5.0, 10.0, color="#EFF6FF", alpha=0.35, zorder=0)

        bars = ax.barh(
            y_pos,
            chart_df["Tong_ket"],
            color=bar_colors,
            height=0.64,
            edgecolor="#FFFFFF",
            linewidth=1.2,
            zorder=3,
        )
        ax.invert_yaxis()

        # Hiển thị đầy đủ Họ + Tên lót + Tên để không bao giờ trùng tên
        ax.set_yticks(y_pos)
        ax.set_yticklabels(all_names_list, fontsize=9.8, fontweight="semibold", color="#0F172A")
        ax.set_xlim(0, 11.45)
        ax.set_xticks(np.arange(0, 11, 1))
        ax.set_xlabel("Điểm tổng kết (Thang điểm 10)", fontsize=10.2, fontweight="bold", color="#334155", labelpad=8)
        ax.set_ylabel("Họ và tên sinh viên", fontsize=10.2, fontweight="bold", color="#334155")
        ax.set_title(
            "BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN",
            fontsize=13.8,
            fontweight="bold",
            color="#0F172A",
            pad=18,
        )

        # Đường ngưỡng đạt 5.0 và đường trung bình lớp
        ax.axvline(5.0, color="#DC2626", linestyle=":", linewidth=1.4, alpha=0.75, zorder=4)
        ax.axvline(avg_score, color="#0F172A", linestyle="--", linewidth=1.8, alpha=0.85, zorder=4)

        # Callout box cho TB lớp
        ax.annotate(
            f"TB lớp: {avg_score:.2f}",
            xy=(avg_score, -0.52),
            xytext=(avg_score, -0.78),
            ha="center",
            va="bottom",
            fontsize=8.6,
            fontweight="bold",
            color="#FFFFFF",
            bbox=dict(boxstyle="round,pad=0.32", facecolor="#0F172A", edgecolor="none"),
            annotation_clip=False,
        )

        # Nhãn điểm + xếp loại sắc nét bên phải mỗi cột
        for bar, score, xl in zip(bars, chart_df["Tong_ket"], chart_df["Xep_loai"]):
            ax.text(
                score + 0.16,
                bar.get_y() + bar.get_height() / 2,
                f"{score:.2f}  ({xl})",
                va="center",
                ha="left",
                fontsize=8.8,
                fontweight="bold",
                color="#0F172A",
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFFFFF", edgecolor="#E2E8F0", alpha=0.92),
                zorder=5,
            )

        ax.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#CBD5E1")
        ax.spines["bottom"].set_color("#CBD5E1")
        ax.legend(handles=legend_handles, frameon=True, facecolor="#FFFFFF", edgecolor="#E2E8F0", ncol=6, loc="upper center", bbox_to_anchor=(0.5, -0.15), fontsize=8.7)

        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    else:
        fig, ax = plt.subplots(figsize=(10.8, 5.5), dpi=160)
        fig.patch.set_facecolor("#FFFFFF")
        ax.set_facecolor("#FAFCFF")

        x_pos = np.arange(len(chart_df))
        # Thanh nền mờ thang 10 phía sau mỗi cột
        ax.bar(x_pos, [10.0] * len(chart_df), color="#EEF2F7", width=0.58, zorder=1)
        ax.axhspan(5.0, 10.0, color="#EFF6FF", alpha=0.32, zorder=0)

        bars = ax.bar(
            x_pos,
            chart_df["Tong_ket"],
            color=bar_colors,
            width=0.58,
            edgecolor="#FFFFFF",
            linewidth=1.2,
            zorder=3,
        )

        # Dùng Tên lót + Tên (2 dòng gọn đẹp) để tránh trùng tên
        two_line_labels = [lbl.replace(" ", "\n", 1) for lbl in mid_last_names]
        ax.set_xticks(x_pos)
        ax.set_xticklabels(two_line_labels, fontsize=9.1, fontweight="bold", color="#0F172A")
        ax.set_ylim(0, 11.2)
        ax.set_yticks(np.arange(0, 11, 1))
        ax.set_xlabel("Tên lót & Tên sinh viên", fontsize=10.2, fontweight="bold", color="#334155", labelpad=8)
        ax.set_ylabel("Điểm tổng kết (Thang điểm 10)", fontsize=10.2, fontweight="bold", color="#334155")
        ax.set_title(
            "BIỂU ĐỒ CỘT ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN",
            fontsize=13.8,
            fontweight="bold",
            color="#0F172A",
            pad=16,
        )

        ax.axhline(5.0, color="#DC2626", linestyle=":", linewidth=1.4, alpha=0.75, zorder=4)
        ax.axhline(avg_score, color="#0F172A", linestyle="--", linewidth=1.8, alpha=0.85, zorder=4)

        ax.annotate(
            f"TB lớp: {avg_score:.2f}",
            xy=(len(chart_df) - 0.55, avg_score),
            xytext=(len(chart_df) - 0.55, avg_score + 0.45),
            ha="right",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
            color="#FFFFFF",
            bbox=dict(boxstyle="round,pad=0.28", facecolor="#0F172A", edgecolor="none"),
            zorder=5,
        )

        for bar, score in zip(bars, chart_df["Tong_ket"]):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                score + 0.22,
                f"{score:.2f}",
                ha="center",
                va="bottom",
                fontsize=9.1,
                fontweight="bold",
                color="#0F172A",
                bbox=dict(boxstyle="round,pad=0.2", facecolor="#FFFFFF", edgecolor="#E2E8F0", alpha=0.92),
                zorder=5,
            )

        ax.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#CBD5E1")
        ax.spines["bottom"].set_color("#CBD5E1")
        ax.legend(handles=legend_handles, frameon=True, facecolor="#FFFFFF", edgecolor="#E2E8F0", ncol=6, loc="upper center", bbox_to_anchor=(0.5, -0.19), fontsize=8.7)

        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    st.markdown("</div>", unsafe_allow_html=True)

with tab_dist:
    order = ["Giỏi", "Khá", "Trung bình", "Yếu"]
    counts = [int((df["Xep_loai"] == k).sum()) for k in order]
    non_zero = [(k, c) for k, c in zip(order, counts) if c > 0]

    d_left, d_right = st.columns([1.12, 1.0], gap="large")
    with d_left:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        fig_pie, ax_pie = plt.subplots(figsize=(5.5, 4.05), dpi=150)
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
                f'<tr>'
                f'<td>{render_badge(xl)}</td>'
                f'<td style="text-align:center;">{rng}</td>'
                f'<td style="text-align:center;font-weight:800;">{cnt} SV</td>'
                f'<td style="text-align:center;font-weight:700;color:#475569;">{pct:.0f}%</td>'
                f'</tr>'
            )
        summary_table_html = clean_html(
            f"""
            <div class="table-card">
                <table class="pro-table">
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

with tab_comp:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    comp_names = ["Chuyên cần (20%)", "Giữa kỳ (30%)", "Cuối kỳ (50%)", "Tổng kết"]
    comp_vals = [
        df["Chuyên cần"].mean(),
        df["Giữa kỳ"].mean(),
        df["Cuối kỳ"].mean(),
        avg_score,
    ]
    comp_colors = ["#3B82F6", "#6366F1", "#0EA5E9", "#10B981"]

    fig_c, ax_c = plt.subplots(figsize=(9.2, 4.1), dpi=150)
    fig_c.patch.set_facecolor("#FFFFFF")
    ax_c.set_facecolor("#FFFFFF")

    bars_c = ax_c.bar(comp_names, comp_vals, color=comp_colors, width=0.5, zorder=3)
    ax_c.set_ylim(0, 10.8)
    ax_c.set_ylabel("Điểm trung bình", fontsize=10, fontweight="bold", color="#334155")
    ax_c.set_title("ĐIỂM TRUNG BÌNH CÁC THÀNH PHẦN CỦA LỚP", fontsize=12.5, fontweight="bold", color="#0F172A", pad=12)
    ax_c.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
    ax_c.spines["top"].set_visible(False)
    ax_c.spines["right"].set_visible(False)
    ax_c.spines["left"].set_color("#CBD5E1")
    ax_c.spines["bottom"].set_color("#CBD5E1")

    for bar, v in zip(bars_c, comp_vals):
        ax_c.text(
            bar.get_x() + bar.get_width() / 2,
            v + 0.2,
            f"{v:.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color="#0F172A",
        )

    plt.tight_layout()
    st.pyplot(fig_c, use_container_width=True)
    plt.close(fig_c)
    st.markdown("</div>", unsafe_allow_html=True)

# ==============================================================================
# FOOTER: HỌ TÊN VÀ MSSV NGƯỜI TẠO ỨNG DỤNG (KÍCH THƯỚC CHỮ NHỎ ĐÚNG YÊU CẦU)
# ==============================================================================
st.markdown(
    clean_html(
        f"""
        <div class="app-footer">
            Web App Quản Lý Điểm Sinh Viên • Người tạo ứng dụng: <strong>{AUTHOR_NAME}</strong> — MSSV: <strong>{AUTHOR_MSSV}</strong>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

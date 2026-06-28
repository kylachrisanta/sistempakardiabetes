# ==============================================================================
# 1. IMPORT LIBRARY
# ==============================================================================
import streamlit as st
import pandas as pd

# ==============================================================================
# 2. KONFIGURASI STREAMLIT
# ==============================================================================
st.set_page_config(
    page_title="Sistem Pakar Diet Diabetes Mellitus",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize Session State
if 'nama' not in st.session_state:
    st.session_state.nama = ""
if 'jenis_kelamin' not in st.session_state:
    st.session_state.jenis_kelamin = "Laki-laki"
if 'umur' not in st.session_state:
    st.session_state.umur = 30
if 'berat_badan' not in st.session_state:
    st.session_state.berat_badan = 60.0
if 'tinggi_badan' not in st.session_state:
    st.session_state.tinggi_badan = 160.0
if 'level_aktivitas' not in st.session_state:
    st.session_state.level_aktivitas = "Sedang"
if 'imt' not in st.session_state:
    st.session_state.imt = None
if 'status_imt' not in st.session_state:
    st.session_state.status_imt = None
if 'bmr' not in st.session_state:
    st.session_state.bmr = None
if 'tee' not in st.session_state:
    st.session_state.tee = None
if 'rekomendasi_menu' not in st.session_state:
    st.session_state.rekomendasi_menu = None
if 'inference_logs' not in st.session_state:
    st.session_state.inference_logs = None
if 'page' not in st.session_state:
    st.session_state.page = "Beranda"

# ==============================================================================
# 3. CSS CUSTOM
# ==============================================================================
st.markdown("""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

    /* Global Typography and Background */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        font-family: 'Outfit', sans-serif;
        background-color: #F4FBF9;
    }
    
    /* Title and Subtitle */
    .main-title {
        font-size: 2.3rem;
        font-weight: 700;
        color: #0F766E; /* Teal */
        text-align: center;
        margin-bottom: 5px;
        line-height: 1.2;
    }
    
    .subtitle {
        font-size: 1.1rem;
        color: #4B5563;
        text-align: center;
        margin-bottom: 25px;
    }

    /* Cards */
    .custom-card,
    div[data-testid="stVerticalBlockBorderHeadingWrapper"],
    div[class*="stVerticalBlockBorderHeadingWrapper"] {
        background-color: #FFFFFF !important;
        border-radius: 12px !important;
        padding: 20px !important;
        box-shadow: 0 4px 15px rgba(15, 118, 110, 0.06) !important;
        border: 1px solid #E6F4F0 !important;
        margin-bottom: 18px !important;
    }

    .card-title {
        font-size: 1.25rem;
        font-weight: 600;
        color: #0F766E;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .card-content {
        color: #374151;
        font-size: 0.95rem;
        line-height: 1.6;
    }

    /* Flowchart / Step Progress */
    .flow-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        margin: 20px 0;
        gap: 5px;
    }

    .flow-step {
        background-color: #E0F2FE; /* Biru muda */
        border: 1.5px solid #BAE6FD;
        color: #0369A1;
        border-radius: 8px;
        padding: 10px 18px;
        font-weight: 600;
        font-size: 0.95rem;
        width: 280px;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.03);
    }

    .flow-arrow {
        color: #0F766E;
        font-size: 1.3rem;
        font-weight: bold;
        margin: 2px 0;
    }

    /* Info and Warning Box */
    .info-box {
        background-color: #F0FDF4; /* Hijau muda */
        border-left: 5px solid #10B981;
        padding: 12px 16px;
        border-radius: 6px;
        margin: 15px 0;
        color: #166534;
        font-size: 0.95rem;
    }
    
    .warning-box {
        background-color: #FFFBEB; /* Kuning muda */
        border-left: 5px solid #F59E0B;
        padding: 12px 16px;
        border-radius: 6px;
        margin: 15px 0;
        color: #78350F;
        font-size: 0.95rem;
    }

    /* Metric Layout */
    .metric-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 15px;
        margin-bottom: 20px;
    }

    .metric-item {
        flex: 1;
        min-width: 140px;
        background: linear-gradient(135deg, #FFFFFF 0%, #F0FDF4 100%);
        border: 1px solid #A7F3D0;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(16, 185, 129, 0.04);
    }

    .metric-label {
        font-size: 0.8rem;
        color: #047857;
        text-transform: uppercase;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 5px;
    }

    .metric-val {
        font-size: 1.6rem;
        font-weight: 700;
        color: #0F766E;
    }

    .metric-unit {
        font-size: 0.85rem;
        color: #374151;
        font-weight: 500;
    }

    .metric-lbl-status {
        display: inline-block;
        margin-top: 5px;
        padding: 2px 10px;
        border-radius: 12px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    
    .status-kurus { background-color: #FEF3C7; color: #D97706; }
    .status-normal { background-color: #D1FAE5; color: #059669; }
    .status-overweight { background-color: #FFEDD5; color: #EA580C; }
    .status-obesitas { background-color: #FEE2E2; color: #DC2626; }

    /* Custom Bullets */
    ul.check-list {
        list-style: none;
        padding-left: 0;
    }
    
    ul.check-list li {
        position: relative;
        padding-left: 24px;
        margin-bottom: 8px;
        font-size: 0.95rem;
    }
    
    ul.check-list li::before {
        content: "✓";
        position: absolute;
        left: 0;
        color: #10B981;
        font-weight: bold;
    }

    /* Trace Logs Area */
    .trace-container {
        background-color: #0F172A;
        color: #F8FAFC;
        font-family: 'Courier New', Courier, monospace;
        padding: 15px;
        border-radius: 8px;
        font-size: 0.85rem;
        line-height: 1.6;
        max-height: 250px;
        overflow-y: auto;
        border: 1px solid #1E293B;
        margin-top: 10px;
    }

    .trace-title {
        color: #38BDF8;
        font-weight: 600;
        margin-bottom: 8px;
        font-size: 0.95rem;
    }

    .trace-rule {
        color: #F472B6; /* Pink untuk Rule */
        font-weight: 600;
    }

    .trace-success {
        color: #34D399; /* Emerald */
    }

    .trace-info {
        color: #94A3B8; /* Slate */
    }
    
    .trace-accent {
        color: #FBBF24; /* Amber */
    }

    /* Footer & General overrides */
    .text-center {
        text-align: center;
    }
    
    .footer-text {
        font-size: 0.8rem;
        color: #6B7280;
        margin-top: 30px;
        text-align: center;
    }

    /* Center the main container and set max-width */
    [data-testid="stMainBlockContainer"] {
        max-width: 1200px !important;
        padding-top: 2rem !important;
        padding-bottom: 2rem !important;
        margin-left: auto !important;
        margin-right: auto !important;
    }

    /* Hide Sidebar and its toggle button */
    [data-testid="stSidebar"] {
        display: none !important;
        width: 0 !important;
    }
    [data-testid="stSidebarCollapseButton"] {
        display: none !important;
    }

    /* Center the element-container of the radio widget to align it to the middle of the page */
    div.element-container:has(div[data-testid="stRadio"]) {
        display: flex !important;
        justify-content: center !important;
        width: 100% !important;
    }

    /* Center the stRadio container itself and its children */
    div[data-testid="stRadio"] {
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        width: 100% !important;
        margin-left: auto !important;
        margin-right: auto !important;
    }

    /* Intermediate wrapper must be transparent and centered */
    div[data-testid="stRadio"] > div {
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
        width: 100% !important;
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
        margin-left: auto !important;
        margin-right: auto !important;
    }

    /* Style for the actual options group card */
    div[data-testid="stRadio"] [role="radiogroup"] {
        display: flex !important;
        flex-direction: row !important;
        justify-content: center !important;
        align-items: center !important;
        gap: 15px !important;
        background-color: #FFFFFF !important;
        padding: 10px 15px !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 12px rgba(15, 118, 110, 0.05) !important;
        border: 1px solid #E6F4F0 !important;
        margin-bottom: 25px !important;
        width: max-content !important;
        margin-left: auto !important;
        margin-right: auto !important;
        align-self: center !important;
    }
    
    /* Hide the radio circles */
    div[data-testid="stRadio"] label > div:first-child {
        display: none !important;
    }

    /* Style the labels as navigation tabs */
    div[data-testid="stRadio"] label {
        background-color: transparent !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 8px 16px !important;
        cursor: pointer !important;
        transition: all 0.2s ease-in-out !important;
    }
    div[data-testid="stRadio"] label p {
        color: #4B5563 !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
    }

    /* Hover effect */
    div[data-testid="stRadio"] label:hover {
        background-color: #E6F4F0 !important;
    }
    div[data-testid="stRadio"] label:hover p {
        color: #0F766E !important;
    }

    /* Active/Checked state using :has() */
    div[data-testid="stRadio"] label:has(input:checked) {
        background-color: #D1FAE5 !important; /* Hijau muda */
        box-shadow: 0 2px 6px rgba(16, 185, 129, 0.15) !important;
    }
    div[data-testid="stRadio"] label:has(input:checked) p {
        color: #0F766E !important; /* Hijau tua */
        font-weight: 600 !important;
    }

    /* Style primary buttons and form submit buttons to be light green (#D1FAE5) with dark green text (#0F766E) */
    div.stButton > button[kind="primary"], 
    div.stFormSubmitButton > button {
        background-color: #D1FAE5 !important;
        color: #0F766E !important;
        border: 1px solid #A7F3D0 !important;
        font-weight: 600 !important;
        transition: all 0.2s ease-in-out !important;
    }
    div.stButton > button[kind="primary"]:hover, 
    div.stFormSubmitButton > button:hover {
        background-color: #A7F3D0 !important;
        color: #0F766E !important;
        border: 1px solid #6EE7B7 !important;
    }

    /* Style input areas (text, number, and select box) to have a white background */
    div[data-testid="stTextInput"] div[data-baseweb="input"],
    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] div[data-baseweb="input"],
    div[data-testid="stNumberInput"] input,
    div[data-testid="stNumberInput"] button,
    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
    div[data-baseweb="input"],
    div[data-baseweb="input"] > div,
    div[data-baseweb="input"] input,
    div[data-baseweb="select"] > div,
    div.stTextInput > div > div,
    div.stNumberInput > div > div,
    div.stSelectbox > div > div {
        background-color: #FFFFFF !important;
        background: #FFFFFF !important;
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# 4. BASIS PENGETAHUAN DATA MAKANAN
# ==============================================================================
data_makanan = [
    {"id": 1, "nama": "Beras Merah", "kategori": "Makanan Pokok", "porsi": "1 piring sedang (100g)", "kalori": 110, "karbohidrat": 23.0, "lemak": 0.9, "protein": 2.6, "gula": 0.0},
    {"id": 2, "nama": "Buah Apel", "kategori": "Buah", "porsi": "1 buah sedang (100g)", "kalori": 52, "karbohidrat": 14.0, "lemak": 0.2, "protein": 0.3, "gula": 10.0},
    {"id": 3, "nama": "Buah Belimbing", "kategori": "Buah", "porsi": "1 buah sedang (100g)", "kalori": 31, "karbohidrat": 6.7, "lemak": 0.3, "protein": 1.0, "gula": 4.0},
    {"id": 4, "nama": "Buah Kiwi", "kategori": "Buah", "porsi": "1 buah sedang (75g)", "kalori": 46, "karbohidrat": 11.3, "lemak": 0.4, "protein": 0.8, "gula": 6.8},
    {"id": 5, "nama": "Buah Nanas", "kategori": "Buah", "porsi": "1 potong sedang (100g)", "kalori": 50, "karbohidrat": 13.1, "lemak": 0.1, "protein": 0.5, "gula": 9.9},
    {"id": 6, "nama": "Buah Pepaya", "kategori": "Buah", "porsi": "1 potong sedang (100g)", "kalori": 43, "karbohidrat": 10.8, "lemak": 0.3, "protein": 0.5, "gula": 7.8},
    {"id": 7, "nama": "Bubur Kacang Hijau", "kategori": "Makanan Pokok", "porsi": "1 mangkok kecil (150g)", "kalori": 108, "karbohidrat": 17.8, "lemak": 3.1, "protein": 3.5, "gula": 5.7},
    {"id": 8, "nama": "Ikan Salmon Panggang", "kategori": "Lauk Hewani", "porsi": "1 potong sedang (75g)", "kalori": 156, "karbohidrat": 0.0, "lemak": 9.8, "protein": 16.5, "gula": 0.0},
    {"id": 9, "nama": "Ikan Tuna Panggang", "kategori": "Lauk Hewani", "porsi": "1 potong sedang (75g)", "kalori": 99, "karbohidrat": 0.0, "lemak": 0.8, "protein": 21.0, "gula": 0.0},
    {"id": 10, "nama": "Jagung Rebus", "kategori": "Makanan Pokok", "porsi": "1 buah sedang (100g)", "kalori": 96, "karbohidrat": 21.0, "lemak": 1.5, "protein": 3.4, "gula": 4.5},
    {"id": 11, "nama": "Kacang Merah", "kategori": "Lauk Nabati", "porsi": "2 sendok makan (50g)", "kalori": 64, "karbohidrat": 11.5, "lemak": 0.3, "protein": 4.4, "gula": 0.0},
    {"id": 12, "nama": "Kacang Tanah", "kategori": "Lauk Nabati", "porsi": "2 sendok makan (30g)", "kalori": 170, "karbohidrat": 4.8, "lemak": 14.7, "protein": 7.8, "gula": 1.4},
    {"id": 13, "nama": "Mentimun", "kategori": "Sayuran", "porsi": "1 buah sedang (100g)", "kalori": 15, "karbohidrat": 3.6, "lemak": 0.1, "protein": 0.7, "gula": 1.7},
    {"id": 14, "nama": "Sayur Bayam", "kategori": "Sayuran", "porsi": "1 mangkok (100g)", "kalori": 23, "karbohidrat": 3.6, "lemak": 0.4, "protein": 2.9, "gula": 0.4},
    {"id": 15, "nama": "Sayur Brokoli", "kategori": "Sayuran", "porsi": "1 mangkok (100g)", "kalori": 34, "karbohidrat": 6.6, "lemak": 0.4, "protein": 2.8, "gula": 1.7},
    {"id": 16, "nama": "Sayur Kubis/Kol", "kategori": "Sayuran", "porsi": "1 mangkok (100g)", "kalori": 25, "karbohidrat": 5.8, "lemak": 0.1, "protein": 1.3, "gula": 3.2},
    {"id": 17, "nama": "Sayur Sawi Hijau", "kategori": "Sayuran", "porsi": "1 mangkok (100g)", "kalori": 25, "karbohidrat": 4.0, "lemak": 0.2, "protein": 2.0, "gula": 0.5},
    {"id": 18, "nama": "Sayur Sawi Putih", "kategori": "Sayuran", "porsi": "1 mangkok (100g)", "kalori": 16, "karbohidrat": 2.4, "lemak": 0.2, "protein": 1.5, "gula": 0.0},
    {"id": 19, "nama": "Susu Bear Brand", "kategori": "Susu", "porsi": "1 kaleng (189ml)", "kalori": 120, "karbohidrat": 9.0, "lemak": 6.8, "protein": 6.2, "gula": 9.0},
    {"id": 20, "nama": "Tahu", "kategori": "Lauk Nabati", "porsi": "1 potong besar (100g)", "kalori": 76, "karbohidrat": 1.9, "lemak": 4.8, "protein": 8.1, "gula": 0.0},
    {"id": 21, "nama": "Telur Rebus", "kategori": "Lauk Hewani", "porsi": "1 butir (50g)", "kalori": 78, "karbohidrat": 0.6, "lemak": 5.3, "protein": 6.3, "gula": 0.3},
    {"id": 22, "nama": "Tempe", "kategori": "Lauk Nabati", "porsi": "2 potong sedang (50g)", "kalori": 96, "karbohidrat": 7.0, "lemak": 5.5, "protein": 9.5, "gula": 0.0},
    {"id": 23, "nama": "Tomat", "kategori": "Sayuran", "porsi": "1 buah sedang (100g)", "kalori": 18, "karbohidrat": 3.9, "lemak": 0.2, "protein": 0.9, "gula": 2.6},
    {"id": 24, "nama": "Wortel", "kategori": "Sayuran", "porsi": "1 buah sedang (100g)", "kalori": 41, "karbohidrat": 9.6, "lemak": 0.2, "protein": 0.9, "gula": 4.7},
    {"id": 26, "nama": "Roti Gandum", "kategori": "Makanan Pokok", "porsi": "2 lembar (60g)", "kalori": 148, "karbohidrat": 24.0, "lemak": 2.4, "protein": 7.2, "gula": 3.0},
    {"id": 27, "nama": "Kentang Rebus", "kategori": "Makanan Pokok", "porsi": "1 buah sedang (150g)", "kalori": 116, "karbohidrat": 26.0, "lemak": 0.1, "protein": 3.0, "gula": 1.3},
    {"id": 28, "nama": "Ubi Ungu Rebus", "kategori": "Makanan Pokok", "porsi": "1 potong sedang (100g)", "kalori": 86, "karbohidrat": 20.0, "lemak": 0.1, "protein": 1.6, "gula": 4.2},
    {"id": 29, "nama": "Ubi Kuning Rebus", "kategori": "Makanan Pokok", "porsi": "1 potong sedang (100g)", "kalori": 90, "karbohidrat": 21.0, "lemak": 0.2, "protein": 2.0, "gula": 4.2},
    {"id": 30, "nama": "Singkong Rebus", "kategori": "Makanan Pokok", "porsi": "1 potong sedang (100g)", "kalori": 146, "karbohidrat": 35.0, "lemak": 0.3, "protein": 1.4, "gula": 1.7},
    {"id": 34, "nama": "Kentang Kukus", "kategori": "Makanan Pokok", "porsi": "1 buah sedang (150g)", "kalori": 114, "karbohidrat": 26.0, "lemak": 0.1, "protein": 2.8, "gula": 1.2},
]

df_makanan = pd.DataFrame(data_makanan)

# ==============================================================================
# 5. RULE BASE FORWARD CHAINING
# ==============================================================================
rules_description = {
    "Rule 1": "IF makanan pokok belum terpilih THEN pilih 1 Makanan Pokok.",
    "Rule 2": "IF makanan pokok sudah terpilih DAN lauk belum terpilih THEN pilih 1 Lauk (Hewani atau Nabati).",
    "Rule 3": "IF lauk sudah terpilih DAN sayuran belum terpilih THEN pilih 1 Sayuran.",
    "Rule 4": "IF sayuran sudah terpilih DAN buah/susu belum terpilih THEN pilih 1 Buah atau 1 Susu (kecuali Susu di siang hari).",
    "Rule 5": "IF komponen dasar lengkap DAN kalori masih di bawah target THEN masukkan makanan tambahan dengan prioritas: 1. Sayuran, 2. Buah, 3. Lauk Nabati, 4. Lauk Hewani, 5. Makanan Pokok.",
    "Rule 6": "IF protein sudah mencapai 20% dari kebutuhan energi THEN jangan tambahkan lauk lagi.",
    "Rule 7": "IF penambahan makanan menyebabkan total gula per jadwal makan melebihi batas 15 gram THEN lewati makanan tersebut.",
    "Rule 8": "IF total karbohidrat sudah mencapai batas THEN jangan tambahkan makanan pokok lagi.",
    "Rule 9": "IF total lemak sudah mencapai batas THEN jangan tambahkan lauk tinggi lemak.",
    "Rule 10": "IF kalori mencapai target atau melebihi batas toleransi (+50 kkal) THEN hentikan pencarian menu."
}

# ==============================================================================
# 6. FUNGSI IMT
# ==============================================================================
def hitung_imt(berat_badan, tinggi_badan):
    """
    IMT = berat_badan / ((tinggi_badan / 100) ** 2)
    """
    imt = berat_badan / ((tinggi_badan / 100) ** 2)
    if imt < 18.5:
        status = "Kurus"
    elif 18.5 <= imt <= 24.9:
        status = "Normal"
    elif 25.0 <= imt <= 29.9:
        status = "Overweight"
    else:
        status = "Obesitas"
    return round(imt, 2), status

# ==============================================================================
# 7. FUNGSI BMR
# ==============================================================================
def hitung_bmr(berat_badan, tinggi_badan, umur, jenis_kelamin):
    """
    Rumus Harris-Benedict:
    Laki-laki : BMR = 66 + (13.7 * berat) + (5 * tinggi) - (6.8 * umur)
    Perempuan : BMR = 655 + (9.6 * berat) + (1.8 * tinggi) - (4.7 * umur)
    """
    if jenis_kelamin == "Laki-laki":
        bmr = 66.5 + (13.7 * berat_badan) + (5 * tinggi_badan) - (6.8 * umur)
    else:
        bmr = 655 + (9.6 * berat_badan) + (1.8 * tinggi_badan) - (4.7 * umur)
    return round(bmr, 2)

# ==============================================================================
# 8. FUNGSI TEE
# ==============================================================================
def hitung_tee(bmr, tingkat_aktivitas):
    """
    TEE = BMR * faktor_aktivitas
    Faktor Aktivitas:
    - Ringan = 1.2
    - Sedang = 1.55
    - Berat = 1.725
    """
    faktor_aktivitas = {
        "Ringan": 1.2,
        "Sedang": 1.55,
        "Berat": 1.725
    }
    faktor = faktor_aktivitas.get(tingkat_aktivitas, 1.2)
    tee = bmr * faktor
    return round(tee, 2)

# ==============================================================================
# 9. FUNGSI FORWARD CHAINING (MESIN INFERENSI)
# ==============================================================================
def forward_chaining_menu(tee):
    """
    Melakukan inferensi Forward Chaining untuk menentukan menu harian (Sarapan, Makan Siang, Makan Malam)
    berdasarkan target kalori per jadwal makan.
    Pembagian Kalori:
    - Sarapan = 30% dari TEE
    - Makan Siang = 40% dari TEE
    - Makan Malam = 30% dari TEE
    Toleransi Kalori: +50 kkal dari target per jadwal makan.
    """
    # Menghitung target kalori per jadwal makan
    target_porsi = {
        "Sarapan": round(0.30 * tee, 2),
        "Makan Siang": round(0.40 * tee, 2),
        "Makan Malam": round(0.30 * tee, 2)
    }
    
    rekomendasi = {}
    logs = []
    
    logs.append(f"<div class='trace-title'>==== LOG INFERENSI FORWARD CHAINING (TEE: {tee:.1f} kkal) ====</div>")
    
    # Kumpulan ID makanan yang sudah terpilih sepanjang hari ini (untuk variasi gizi)
    makanan_terpilih_hari_ini = set()
    
    # Jalankan inferensi untuk setiap jadwal makan
    for jadwal, target_kalori in target_porsi.items():
        logs.append(f"<span class='trace-accent'><b>[+] Memulai Penentuan Menu: {jadwal} (Target: {target_kalori:.1f} kkal)</b></span>")
        
        # Fakta-fakta awal di working memory untuk jadwal makan ini
        selected_items = []
        current_calories = 0.0
        current_sugar = 0.0
        current_protein = 0.0
        current_carbohydrate = 0.0
        current_fat = 0.0
        toleransi_kalori = target_kalori + 50.0
        
        # Status komponen gizi terpilih
        pokok_terpilih = False
        lauk_terpilih = False
        sayur_terpilih = False
        buah_atau_susu_terpilih = False
        
        iterasi = 1
        keep_looping = True
        
        while keep_looping:
            # Rule 10: Cek apakah kalori saat ini sudah melebihi target
            if current_calories >= target_kalori:
                logs.append(f"   <span class='trace-rule'>[Rule 10 Terpicu]</span> Kalori saat ini ({current_calories:.1f} kkal) telah mencapai/melebihi target kalori ({target_kalori:.1f} kkal). Menghentikan pencarian menu {jadwal}.")
                break
            
            # Cari kandidat makanan berikutnya
            kandidat_ditemukan = False
            
            # Iterasi 1: Cari makanan yang belum terpilih hari ini (Variasi)
            # Iterasi 2 (Fallback): Cari dari semua makanan jika tidak ada yang cocok demi memenuhi kebutuhan kalori
            for fallback_mode in [False, True]:
                if kandidat_ditemukan:
                    break
                    
                for item in data_makanan:
                    # 1. Pastikan makanan belum ada di jadwal makan ini
                    if item['id'] in [x['id'] for x in selected_items]:
                        continue
                    
                    # 2. Cek variasi harian (kecuali jika mode fallback)
                    if not fallback_mode and item['id'] in makanan_terpilih_hari_ini:
                        continue
                        
                    # 3. Rule 4 (Susu): Makan Siang tidak boleh mengandung Susu
                    if jadwal == "Makan Siang" and item['kategori'] == "Susu":
                        continue
                    
                    # --- EVALUASI ATURAN INFERENSI ---
                    
                    # Rule 1: Makanan Pokok belum terpilih -> Pilih Makanan Pokok
                    if not pokok_terpilih:
                        if item['kategori'] == "Makanan Pokok":
                            # Rule 8: IF total karbohidrat sudah mencapai batas THEN jangan tambahkan makanan pokok lagi
                            limit_karbohidrat = (0.60 * target_kalori) / 4
                            if current_carbohydrate >= limit_karbohidrat or (current_carbohydrate + item['karbohidrat'] > limit_karbohidrat):
                                logs.append(f"   <span class='trace-rule'>[Rule 8 Terpicu]</span> Karbohidrat telah mencapai batas ({current_carbohydrate + item['karbohidrat']:.0f} g >= {limit_karbohidrat:.0f} g). Melewati {item['nama']}.")
                                continue
                                
                            # Rule 7: Batasi gula maksimal 15 gram per jadwal makan
                            if current_sugar + item['gula'] > 15.0:
                                logs.append(f"   <span class='trace-rule'>[Rule 7 Terpicu]</span> Melewati '{item['nama']}' (gula: {item['gula']}g) karena total gula akan melebihi batas 15g.")
                                continue
                            if current_calories + item['kalori'] <= toleransi_kalori:
                                selected_items.append(item)
                                current_calories += item['kalori']
                                current_sugar += item['gula']
                                current_protein += item['protein']
                                current_carbohydrate += item['karbohidrat']
                                current_fat += item['lemak']
                                makanan_terpilih_hari_ini.add(item['id'])
                                pokok_terpilih = True
                                kandidat_ditemukan = True
                                logs.append(f"   <span class='trace-rule'>[Rule 1 Terpicu]</span> Makanan pokok belum terpilih. Memasukkan <span class='trace-success'>'{item['nama']}' ({item['kalori']} kkal)</span>. Total Kalori: {current_calories:.1f} kkal, Gula: {current_sugar:.1f} g, Protein: {current_protein:.1f} g, Karbohidrat: {current_carbohydrate:.1f} g, Lemak: {current_fat:.1f} g.")
                                break
                                
                    # Rule 2: Lauk belum terpilih -> Pilih Lauk (Hewani atau Nabati)
                    elif not lauk_terpilih:
                        if item['kategori'] in ["Lauk Hewani", "Lauk Nabati"]:
                            # Rule 9: IF total lemak sudah mencapai batas THEN jangan tambahkan lauk tinggi lemak
                            if item['lemak'] >= 5.0:
                                limit_fat = (0.25 * target_kalori) / 9
                                if current_fat >= limit_fat or (current_fat + item['lemak'] > limit_fat):
                                    logs.append(f"   <span class='trace-rule'>[Rule 9 Terpicu]</span> Lemak telah mencapai batas ({current_fat + item['lemak']:.0f} g >= {limit_fat:.0f} g). Melewati {item['nama']}.")
                                    continue
                                    
                            # Rule 7: Batasi gula maksimal 15 gram per jadwal makan
                            if current_sugar + item['gula'] > 15.0:
                                logs.append(f"   <span class='trace-rule'>[Rule 7 Terpicu]</span> Melewati '{item['nama']}' (gula: {item['gula']}g) karena total gula akan melebihi batas 15g.")
                                continue
                            if current_calories + item['kalori'] <= toleransi_kalori:
                                selected_items.append(item)
                                current_calories += item['kalori']
                                current_sugar += item['gula']
                                current_protein += item['protein']
                                current_carbohydrate += item['karbohidrat']
                                current_fat += item['lemak']
                                makanan_terpilih_hari_ini.add(item['id'])
                                lauk_terpilih = True
                                kandidat_ditemukan = True
                                logs.append(f"   <span class='trace-rule'>[Rule 2 Terpicu]</span> Lauk belum terpilih. Memasukkan <span class='trace-success'>'{item['nama']}' ({item['kalori']} kkal)</span>. Total Kalori: {current_calories:.1f} kkal, Gula: {current_sugar:.1f} g, Protein: {current_protein:.1f} g, Karbohidrat: {current_carbohydrate:.1f} g, Lemak: {current_fat:.1f} g.")
                                break
                                
                    # Rule 3: Sayuran belum terpilih -> Pilih Sayuran
                    elif not sayur_terpilih:
                        if item['kategori'] == "Sayuran":
                            # Rule 7: Batasi gula maksimal 15 gram per jadwal makan
                            if current_sugar + item['gula'] > 15.0:
                                logs.append(f"   <span class='trace-rule'>[Rule 7 Terpicu]</span> Melewati '{item['nama']}' (gula: {item['gula']}g) karena total gula akan melebihi batas 15g.")
                                continue
                            if current_calories + item['kalori'] <= toleransi_kalori:
                                selected_items.append(item)
                                current_calories += item['kalori']
                                current_sugar += item['gula']
                                current_protein += item['protein']
                                current_carbohydrate += item['karbohidrat']
                                current_fat += item['lemak']
                                makanan_terpilih_hari_ini.add(item['id'])
                                sayur_terpilih = True
                                kandidat_ditemukan = True
                                logs.append(f"   <span class='trace-rule'>[Rule 3 Terpicu]</span> Sayuran belum terpilih. Memasukkan <span class='trace-success'>'{item['nama']}' ({item['kalori']} kkal)</span>. Total Kalori: {current_calories:.1f} kkal, Gula: {current_sugar:.1f} g, Protein: {current_protein:.1f} g, Karbohidrat: {current_carbohydrate:.1f} g, Lemak: {current_fat:.1f} g.")
                                break
                                
                    # Rule 4: Buah atau Susu belum terpilih -> Pilih Buah atau Susu
                    elif not buah_atau_susu_terpilih:
                        if item['kategori'] in ["Buah", "Susu"]:
                            # Rule 7: Batasi gula maksimal 15 gram per jadwal makan
                            if current_sugar + item['gula'] > 15.0:
                                logs.append(f"   <span class='trace-rule'>[Rule 7 Terpicu]</span> Melewati '{item['nama']}' (gula: {item['gula']}g) karena total gula akan melebihi batas 15g.")
                                continue
                            if current_calories + item['kalori'] <= toleransi_kalori:
                                selected_items.append(item)
                                current_calories += item['kalori']
                                current_sugar += item['gula']
                                current_protein += item['protein']
                                current_carbohydrate += item['karbohidrat']
                                current_fat += item['lemak']
                                makanan_terpilih_hari_ini.add(item['id'])
                                buah_atau_susu_terpilih = True
                                kandidat_ditemukan = True
                                logs.append(f"   <span class='trace-rule'>[Rule 4 Terpicu]</span> Buah/Susu belum terpilih. Memasukkan <span class='trace-success'>'{item['nama']}' ({item['kalori']} kkal)</span>. Total Kalori: {current_calories:.1f} kkal, Gula: {current_sugar:.1f} g, Protein: {current_protein:.1f} g, Karbohidrat: {current_carbohydrate:.1f} g, Lemak: {current_fat:.1f} g.")
                                break
                                
                    # Rule 5: Komponen dasar lengkap, tapi kalori masih kurang -> Tambahkan lauk atau penunjang lain berdasarkan prioritas
                    else:
                        prioritas_kategori = ["Sayuran", "Buah", "Lauk Nabati", "Lauk Hewani", "Makanan Pokok"]
                        item_ditemukan = False
                        
                        for kategori_target in prioritas_kategori:
                            if item_ditemukan:
                                break
                                
                            for sub_item in data_makanan:
                                # 1. Pastikan makanan belum ada di jadwal makan ini
                                if sub_item['id'] in [x['id'] for x in selected_items]:
                                    continue
                                
                                # 2. Cek variasi harian (kecuali jika mode fallback)
                                if not fallback_mode and sub_item['id'] in makanan_terpilih_hari_ini:
                                    continue
                                    
                                # 3. Cek kategori target
                                if sub_item['kategori'] == kategori_target:
                                    # Rule 8: IF total karbohidrat sudah mencapai batas THEN jangan tambahkan makanan pokok lagi
                                    if kategori_target == "Makanan Pokok":
                                        limit_karbohidrat = (0.60 * target_kalori) / 4
                                        if current_carbohydrate >= limit_karbohidrat or (current_carbohydrate + sub_item['karbohidrat'] > limit_karbohidrat):
                                            logs.append(f"   <span class='trace-rule'>[Rule 8 Terpicu]</span> Karbohidrat telah mencapai batas ({current_carbohydrate + sub_item['karbohidrat']:.0f} g >= {limit_karbohidrat:.0f} g). Melewati {sub_item['nama']}.")
                                            continue
                                            
                                    # Rule 6: IF protein sudah mencapai 20% dari kebutuhan energi THEN jangan tambahkan lauk lagi
                                    if kategori_target in ["Lauk Hewani", "Lauk Nabati"]:
                                        # Protein menyumbang sekitar 20% dari target energi, 1 gram protein = 4 kkal
                                        limit_protein = (0.20 * target_kalori) / 4
                                        if current_protein >= limit_protein or (current_protein + sub_item['protein'] > limit_protein):
                                            logs.append(f"   <span class='trace-rule'>[Rule 6 Terpicu]</span> Melewati '{sub_item['nama']}' ({sub_item['kategori']}) karena protein sudah mencapai 20% dari kebutuhan energi ({current_protein + sub_item['protein']:.1f}g >= {limit_protein:.1f}g).")
                                            continue
                                            
                                    # Rule 9: IF total lemak sudah mencapai batas THEN jangan tambahkan lauk tinggi lemak
                                    if kategori_target in ["Lauk Hewani", "Lauk Nabati"] and sub_item['lemak'] >= 5.0:
                                        limit_fat = (0.25 * target_kalori) / 9
                                        if current_fat >= limit_fat or (current_fat + sub_item['lemak'] > limit_fat):
                                            logs.append(f"   <span class='trace-rule'>[Rule 9 Terpicu]</span> Lemak telah mencapai batas ({current_fat + sub_item['lemak']:.0f} g >= {limit_fat:.0f} g). Melewati {sub_item['nama']}.")
                                            continue
                                            
                                    # Rule 7: Batasi gula maksimal 15 gram per jadwal makan
                                    if current_sugar + sub_item['gula'] > 15.0:
                                        logs.append(f"   <span class='trace-rule'>[Rule 7 Terpicu]</span> Melewati '{sub_item['nama']}' (gula: {sub_item['gula']}g) karena total gula akan melebihi batas 15g.")
                                        continue
                                        
                                    if current_calories + sub_item['kalori'] <= toleransi_kalori:
                                        selected_items.append(sub_item)
                                        current_calories += sub_item['kalori']
                                        current_sugar += sub_item['gula']
                                        current_protein += sub_item['protein']
                                        current_carbohydrate += sub_item['karbohidrat']
                                        current_fat += sub_item['lemak']
                                        makanan_terpilih_hari_ini.add(sub_item['id'])
                                        kandidat_ditemukan = True
                                        item_ditemukan = True
                                        logs.append(f"   <span class='trace-rule'>[Rule 5 Terpicu]</span> Kalori belum mencapai target. Menambahkan '{kategori_target}': <span class='trace-success'>'{sub_item['nama']}' ({sub_item['kalori']} kkal)</span>. Total Kalori: {current_calories:.1f} kkal, Gula: {current_sugar:.1f} g, Protein: {current_protein:.1f} g, Karbohidrat: {current_carbohydrate:.1f} g, Lemak: {current_fat:.1f} g.")
                                        break
                        
                        if item_ditemukan:
                            break
                
            # Jika dalam loop tidak menemukan kandidat makanan apa pun yang muat dalam toleransi kalori
            if not kandidat_ditemukan:
                logs.append(f"   <span class='trace-info'>[Info] Tidak ada makanan lain yang memenuhi aturan dan batasan kalori ({toleransi_kalori:.1f} kkal).</span>")
                keep_looping = False
            
            iterasi += 1
            if iterasi > 12:  # Safety break
                break
        
        # Simpan hasil menu untuk jadwal makan ini
        rekomendasi[jadwal] = {
            "menu": selected_items,
            "target": target_kalori,
            "total_kalori": round(current_calories, 2),
            "total_protein": round(sum(x['protein'] for x in selected_items), 2),
            "total_karbohidrat": round(sum(x['karbohidrat'] for x in selected_items), 2),
            "total_lemak": round(sum(x['lemak'] for x in selected_items), 2),
            "total_gula": round(sum(x['gula'] for x in selected_items), 2)
        }
        logs.append(f"<span class='trace-info'><b>Result:</b> Menu {jadwal} selesai disusun. Total kalori: {current_calories:.1f} kkal (Target: {target_kalori:.1f} kkal).</span>\n")
        
    return rekomendasi, logs

# ==============================================================================
# SYNC URL QUERY PARAMETERS FOR PERSISTENT STATE ON REFRESH
# ==============================================================================
def save_state_to_url():
    try:
        # Modern Streamlit
        st.query_params["nama"] = st.session_state.nama
        st.query_params["jenis_kelamin"] = st.session_state.jenis_kelamin
        st.query_params["umur"] = str(st.session_state.umur)
        st.query_params["berat_badan"] = str(st.session_state.berat_badan)
        st.query_params["tinggi_badan"] = str(st.session_state.tinggi_badan)
        st.query_params["level_aktivitas"] = st.session_state.level_aktivitas
        st.query_params["page"] = st.session_state.page
    except AttributeError:
        # Older Streamlit
        try:
            params = {
                "nama": [st.session_state.nama],
                "jenis_kelamin": [st.session_state.jenis_kelamin],
                "umur": [str(st.session_state.umur)],
                "berat_badan": [str(st.session_state.berat_badan)],
                "tinggi_badan": [str(st.session_state.tinggi_badan)],
                "level_aktivitas": [st.session_state.level_aktivitas],
                "page": [st.session_state.page]
            }
            st.experimental_set_query_params(**params)
        except:
            pass

def clear_query_params():
    try:
        # Modern Streamlit
        st.query_params.clear()
    except AttributeError:
        # Older Streamlit
        try:
            st.experimental_set_query_params()
        except:
            pass

def load_state_from_url():
    def get_param(key, default):
        try:
            # Modern Streamlit
            if key in st.query_params:
                return st.query_params[key]
        except AttributeError:
            pass
        try:
            # Older Streamlit
            params = st.experimental_get_query_params()
            if key in params and len(params[key]) > 0:
                return params[key][0]
        except:
            pass
        return default

    # Only load if page parameter is in URL
    url_page = get_param("page", None)
    if url_page is not None:
        st.session_state.page = url_page
        st.session_state.nama = get_param("nama", "")
        st.session_state.jenis_kelamin = get_param("jenis_kelamin", "Laki-laki")
        try:
            st.session_state.umur = int(get_param("umur", "30"))
        except ValueError:
            st.session_state.umur = 30
            
        try:
            st.session_state.berat_badan = float(get_param("berat_badan", "60.0"))
        except ValueError:
            st.session_state.berat_badan = 60.0
            
        try:
            st.session_state.tinggi_badan = float(get_param("tinggi_badan", "160.0"))
        except ValueError:
            st.session_state.tinggi_badan = 160.0
            
        st.session_state.level_aktivitas = get_param("level_aktivitas", "Sedang")
        
        # Calculate derived values if we are on Hasil page
        if st.session_state.page == "Hasil":
            imt, status_imt = hitung_imt(st.session_state.berat_badan, st.session_state.tinggi_badan)
            bmr = hitung_bmr(st.session_state.berat_badan, st.session_state.tinggi_badan, st.session_state.umur, st.session_state.jenis_kelamin)
            tee = hitung_tee(bmr, st.session_state.level_aktivitas)
            
            st.session_state.imt = imt
            st.session_state.status_imt = status_imt
            st.session_state.bmr = bmr
            st.session_state.tee = tee
            
            rekomendasi, logs = forward_chaining_menu(tee)
            st.session_state.rekomendasi_menu = rekomendasi
            st.session_state.inference_logs = logs

# Run initial load on start
if 'loaded_from_url' not in st.session_state:
    load_state_from_url()
    st.session_state.loaded_from_url = True

# ==============================================================================
# 10. HEADER DAN NAVIGASI HORIZONTAL
# ==============================================================================
# Global Header
st.markdown('<h1 class="main-title">Rekomendasi Menu Makanan Bagi Penderita Diabetes Mellitus<br/>Berdasarkan Kebutuhan Energi Harian</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Menggunakan Metode Forward Chaining</p>', unsafe_allow_html=True)

# Page Mapping
page_to_nav = {
    "Beranda": "🏠 Beranda",
    "Konsultasi": "🩺 Konsultasi Diet Diabetes",
    "Hasil": "📊 Hasil Rekomendasi"
}
nav_to_page = {v: k for k, v in page_to_nav.items()}

nav_options = [
    "🏠 Beranda",
    "🩺 Konsultasi Diet Diabetes",
    "📊 Hasil Rekomendasi"
]

# Find current index based on session state page
if st.session_state.page not in page_to_nav:
    st.session_state.page = "Beranda"

current_nav = page_to_nav[st.session_state.page]
nav_index = nav_options.index(current_nav)

# Render horizontal navigation using st.radio
nav_choice = st.radio(
    label="Navigasi Halaman",
    options=nav_options,
    index=nav_index,
    horizontal=True,
    label_visibility="collapsed"
)

# Update session state page based on selection
if nav_choice != current_nav:
    st.session_state.page = nav_to_page[nav_choice]
    save_state_to_url()
    st.rerun()

# ==============================================================================
# 11. HALAMAN BERANDA
# ==============================================================================
if st.session_state.page == "Beranda":
    
    st.markdown(f"""
    <div class="custom-card">
        <div class="card-title">Deskripsi Aplikasi</div>
        <div class="card-content">
            Aplikasi ini membantu penderita Diabetes Mellitus memperoleh rekomendasi menu makanan sehat berdasarkan kebutuhan energi harian menggunakan metode <b>Forward Chaining</b>. 
            Sistem akan menghitung status antropometri tubuh Anda untuk menentukan kebutuhan energi dasar dan total energi harian. Selanjutnya, aturan-aturan pakar akan dievaluasi untuk menyusun menu makanan harian yang tepat.
        </div>
        <div class="info-box">
            ⚠️ <b>Disclaimer:</b> Aplikasi ini dibuat berdasarkan penelitian jurnal ilmiah dan hanya digunakan sebagai alat bantu rekomendasi awal, bukan sebagai pengganti konsultasi langsung dengan dokter spesialis atau ahli gizi (nutritionist).
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="custom-card">
        <div class="card-title">Informasi Singkat Parameter Tubuh</div>
        <div class="card-content">
            <ul class="check-list">
                <li><b>IMT (Indeks Massa Tubuh)</b>: Digunakan untuk mengetahui status berat badan Anda (Kurus, Normal, Overweight, Obesitas).</li>
                <li><b>BMR (Basal Metabolic Rate)</b>: Kebutuhan energi dasar yang diperlukan tubuh untuk menjalankan fungsi organ vital dalam keadaan istirahat total.</li>
                <li><b>TEE (Total Energy Expenditure)</b>: Jumlah total energi (kalori) yang dibutuhkan tubuh dalam sehari setelah memperhitungkan tingkat aktivitas fisik.</li>
                <li><b>Forward Chaining</b>: Metode penelusuran sistem pakar yang memulai dari fakta-fakta yang ada (nilai TEE dan aturan diet) untuk menarik kesimpulan berupa susunan menu makanan sehat.</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Button to go to consultation page
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Mulai Konsultasi Diet 🩺", use_container_width=True, type="primary"):
        st.session_state.page = "Konsultasi"
        save_state_to_url()
        st.rerun()

# ==============================================================================
# 12. HALAMAN KONSULTASI
# ==============================================================================
elif st.session_state.page == "Konsultasi":
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.subheader("Form Data Pengguna")
        
        with st.form("form_konsultasi"):
            input_nama = st.text_input("Nama Lengkap", value=st.session_state.nama, placeholder="Masukkan nama Anda...")
            
            # Columns inside form
            form_col1, form_col2 = st.columns(2)
            with form_col1:
                input_jk = st.radio("Jenis Kelamin", options=["Laki-laki", "Perempuan"], index=0 if st.session_state.jenis_kelamin == "Laki-laki" else 1)
                input_umur = st.number_input("Umur (Tahun)", min_value=1, max_value=120, value=int(st.session_state.umur), step=1)
            with form_col2:
                input_bb = st.number_input("Berat Badan (kg)", min_value=10.0, max_value=250.0, value=float(st.session_state.berat_badan), step=0.5)
                input_tb = st.number_input("Tinggi Badan (cm)", min_value=50.0, max_value=250.0, value=float(st.session_state.tinggi_badan), step=0.5)
                
            input_aktivitas = st.selectbox(
                "Level Aktivitas Fisik",
                options=["Ringan", "Sedang", "Berat"],
                index=["Ringan", "Sedang", "Berat"].index(st.session_state.level_aktivitas)
            )
            
            submit_button = st.form_submit_button("Proses Konsultasi", use_container_width=True)
        
        if submit_button:
            if not input_nama.strip():
                st.error("⚠️ Nama lengkap tidak boleh kosong!")
            else:
                # Save input data to state
                st.session_state.nama = input_nama
                st.session_state.jenis_kelamin = input_jk
                st.session_state.umur = input_umur
                st.session_state.berat_badan = input_bb
                st.session_state.tinggi_badan = input_tb
                st.session_state.level_aktivitas = input_aktivitas
                
                # Perhitungan Fisik
                imt, status_imt = hitung_imt(input_bb, input_tb)
                bmr = hitung_bmr(input_bb, input_tb, input_umur, input_jk)
                tee = hitung_tee(bmr, input_aktivitas)
                
                # Simpan hasil ke session state
                st.session_state.imt = imt
                st.session_state.status_imt = status_imt
                st.session_state.bmr = bmr
                st.session_state.tee = tee
                
                # Jalankan Forward Chaining
                rekomendasi, logs = forward_chaining_menu(tee)
                st.session_state.rekomendasi_menu = rekomendasi
                st.session_state.inference_logs = logs
                
                # Redirect ke halaman hasil
                st.success("Konsultasi berhasil diproses! Mengalihkan ke halaman hasil...")
                st.session_state.page = "Hasil"
                save_state_to_url()
                st.rerun()

    with col2:
        st.markdown("""
        <div class="custom-card">
            <div class="card-title">Penjelasan Level Aktivitas</div>
            <div class="card-content">
                <p>Pilih level aktivitas fisik yang paling mendekati rutinitas harian Anda untuk akurasi perhitungan kalori:</p>
                <div style="margin-bottom: 12px; padding: 10px; background-color: #F8FAFC; border-radius: 6px; border-left: 3px solid #94A3B8;">
                    <b style="color: #475569;">🔋 Ringan (Faktor: 1.2)</b><br/>
                    Aktivitas dengan sangat sedikit pergerakan tubuh atau olahraga. Contoh: rebahan seharian, bekerja hanya duduk di kantor, jarang olahraga, atau sedang sakit sehingga hanya beristirahat di tempat tidur.
                </div>
                <div style="margin-bottom: 12px; padding: 10px; background-color: #F0FDF4; border-radius: 6px; border-left: 3px solid #10B981;">
                    <b style="color: #047857;">⚡ Sedang (Faktor: 1.55)</b><br/>
                    Aktivitas dengan pergerakan tubuh yang cukup aktif. Pada aktivitas ini dilakukan olahraga ringan-sedang secara rutin dan tubuh tidak terlalu santai maupun terlalu aktif.
                </div>
                <div style="padding: 10px; background-color: #EFF6FF; border-radius: 6px; border-left: 3px solid #3B82F6;">
                    <b style="color: #1D4ED8;">🔥 Berat (Faktor: 1.725)</b><br/>
                    Aktivitas fisik yang sangat aktif dan menguras energi secara intensif. Contoh: kuli bangunan, pemain sepak bola, pelari, pekerja lapangan kasar.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==============================================================================
# 13. HALAMAN HASIL REKOMENDASI
# ==============================================================================
elif st.session_state.page == "Hasil":
    if st.session_state.imt is None:
        st.markdown(f"""
        <div class="warning-box">
            ⚠️ <b>Peringatan:</b> Anda belum memasukkan data konsultasi. Silakan masuk ke halaman <b>Konsultasi Diet Diabetes</b> terlebih dahulu untuk menghitung kebutuhan kalori Anda.
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Ke Halaman Konsultasi 🩺", type="primary"):
            st.session_state.page = "Konsultasi"
            st.rerun()
            
    else:
        # Layout Utama Hasil
        # 1. Ringkasan Data Pengguna
        st.markdown(f"""
        <div class="custom-card">
            <div class="card-title">Data Profil Pengguna</div>
            <div class="card-content">
                <table style="width: 100%; border-collapse: collapse; font-size: 0.95rem;">
                    <tr>
                        <td style="width: 20%; padding: 5px 0; font-weight: 600; color: #0F766E;">Nama</td>
                        <td style="width: 30%; padding: 5px 0;">: {st.session_state.nama}</td>
                        <td style="width: 20%; padding: 5px 0; font-weight: 600; color: #0F766E;">Tinggi Badan</td>
                        <td style="width: 30%; padding: 5px 0;">: {st.session_state.tinggi_badan} cm</td>
                    </tr>
                    <tr>
                        <td style="padding: 5px 0; font-weight: 600; color: #0F766E;">Jenis Kelamin</td>
                        <td style="padding: 5px 0;">: {st.session_state.jenis_kelamin}</td>
                        <td style="padding: 5px 0; font-weight: 600; color: #0F766E;">Berat Badan</td>
                        <td style="padding: 5px 0;">: {st.session_state.berat_badan} kg</td>
                    </tr>
                    <tr>
                        <td style="padding: 5px 0; font-weight: 600; color: #0F766E;">Umur</td>
                        <td style="padding: 5px 0;">: {st.session_state.umur} Tahun</td>
                        <td style="padding: 5px 0; font-weight: 600; color: #0F766E;">Aktivitas Fisik</td>
                        <td style="padding: 5px 0;">: {st.session_state.level_aktivitas}</td>
                    </tr>
                </table>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # 2. Metrik Hasil Perhitungan
        st.markdown("<h3 style='margin-bottom:10px;'>Metrik Status Kesehatan & Kalori</h3>", unsafe_allow_html=True)
        
        # Map class for IMT Status
        imt_class = "status-normal"
        if st.session_state.status_imt == "Kurus":
            imt_class = "status-kurus"
        elif st.session_state.status_imt == "Overweight":
            imt_class = "status-overweight"
        elif st.session_state.status_imt == "Obesitas":
            imt_class = "status-obesitas"
            
        st.markdown(f"""
        <div class="metric-grid">
            <div class="metric-item">
                <div class="metric-label">Indeks Massa Tubuh (IMT)</div>
                <div class="metric-val">{st.session_state.imt}</div>
                <span class="metric-lbl-status {imt_class}">{st.session_state.status_imt}</span>
            </div>
            <div class="metric-item">
                <div class="metric-label">Basal Metabolic Rate (BMR)</div>
                <div class="metric-val">{st.session_state.bmr}</div>
                <div class="metric-unit">kkal / hari</div>
            </div>
            <div class="metric-item" style="border: 2px solid #10B981; background: linear-gradient(135deg, #FFFFFF 0%, #ECFDF5 100%);">
                <div class="metric-label" style="color:#065F46; font-weight:700;">Total Energy Expenditure (TEE)</div>
                <div class="metric-val" style="color:#047857; font-size:1.8rem;">{st.session_state.tee}</div>
                <div class="metric-unit" style="color:#065F46; font-weight:600;">kkal / hari (Target Diet)</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # 3. Pembagian Kalori Harian
        with st.container(border=True):
            st.markdown("<div class='card-title'>⚖️ Distribusi Target Kalori Menu Harian</div>", unsafe_allow_html=True)
            
            rec = st.session_state.rekomendasi_menu
            
            col_sar, col_sia, col_mal = st.columns(3)
            with col_sar:
                s_target = rec['Sarapan']['target']
                s_act = rec['Sarapan']['total_kalori']
                s_pct = min(1.0, s_act / s_target) if s_target > 0 else 0
                st.metric("Sarapan (30% TEE)", f"{s_act:.1f} / {s_target:.1f} kkal")
                st.progress(s_pct)
                st.caption(f"Realisasi kalori menu: {s_pct*100:.1f}% dari target sarapan")
                
            with col_sia:
                si_target = rec['Makan Siang']['target']
                si_act = rec['Makan Siang']['total_kalori']
                si_pct = min(1.0, si_act / si_target) if si_target > 0 else 0
                st.metric("Makan Siang (40% TEE)", f"{si_act:.1f} / {si_target:.1f} kkal")
                st.progress(si_pct)
                st.caption(f"Realisasi kalori menu: {si_pct*100:.1f}% dari target makan siang")
                
            with col_mal:
                m_target = rec['Makan Malam']['target']
                m_act = rec['Makan Malam']['total_kalori']
                m_pct = min(1.0, m_act / m_target) if m_target > 0 else 0
                st.metric("Makan Malam (30% TEE)", f"{m_act:.1f} / {m_target:.1f} kkal")
                st.progress(m_pct)
                st.caption(f"Realisasi kalori menu: {m_pct*100:.1f}% dari target makan malam")
        
        # 4. Hasil Susunan Menu Makanan Sehat
        st.markdown("<h3 style='margin-bottom:10px;'>🍽️ Susunan Menu Makanan Hasil Inferensi</h3>", unsafe_allow_html=True)
        
        for jadwal in ["Sarapan", "Makan Siang", "Makan Malam"]:
            with st.container(border=True):
                emoji_map = {"Sarapan": "🌅", "Makan Siang": "☀️", "Makan Malam": "🌙"}
                st.markdown(f"<div class='card-title'>{emoji_map.get(jadwal, '🍽️')} Menu {jadwal}</div>", unsafe_allow_html=True)
                
                jadwal_data = rec[jadwal]
                menu_items = jadwal_data['menu']
                
                if len(menu_items) == 0:
                    st.info("Tidak ada makanan yang cocok yang dapat disusun untuk jadwal makan ini.")
                else:
                    # Build table
                    table_rows = []
                    for item in menu_items:
                        table_rows.append({
                            "Nama Makanan": item['nama'],
                            "Kategori": item['kategori'],
                            "Takaran Porsi": item.get('porsi', '-'),
                            "Kalori (kkal)": item['kalori'],
                            "Karbohidrat (g)": item['karbohidrat'],
                            "Lemak (g)": item['lemak'],
                            "Protein (g)": item['protein'],
                            "Gula (g)": item['gula']
                        })
                    df_menu_tabel = pd.DataFrame(table_rows)
                    
                    # Show Table
                    st.dataframe(df_menu_tabel, use_container_width=True, hide_index=True)
                    
                    # Show Nutrients Summary for this meal
                    st.markdown(f"""
                    <div style="background-color: #F8FAFC; padding: 12px; border-radius: 8px; border: 1px solid #CBD5E1; margin-top: 10px; margin-bottom: 12px;">
                        <span style="font-weight:600; color:#0F766E;">Total Nutrisi Menu {jadwal}:</span>
                        <span style="margin-left: 15px;">🔥 Kalori: <b>{jadwal_data['total_kalori']} kkal</b></span> | 
                        <span style="margin-left: 10px;">🌾 Karbohidrat: <b>{jadwal_data['total_karbohidrat']} g</b></span> | 
                        <span style="margin-left: 10px;">🥩 Protein: <b>{jadwal_data['total_protein']} g</b></span> | 
                        <span style="margin-left: 10px;">🧈 Lemak: <b>{jadwal_data['total_lemak']} g</b></span> | 
                        <span style="margin-left: 10px;">🍬 Gula: <b>{jadwal_data['total_gula']} g</b></span>
                    </div>
                    """, unsafe_allow_html=True)
            

        # 6. Kesimpulan & Penutup
        st.markdown(f"""
        <div class="custom-card" style="border-left: 5px solid #0F766E; background-color: #F0FDFA;">
            <div class="card-title" style="color: #0F766E;">Kesimpulan</div>
            <div class="card-content" style="color: #0F766E; font-weight: 500;">
                Berdasarkan data tubuh dan tingkat aktivitas yang dimasukkan, sistem menghitung IMT, BMR dan TEE untuk menentukan kebutuhan energi harian.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Action Buttons (Reset)
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Ulangi Konsultasi / Reset Data 🔄", type="secondary"):
            # Reset session state
            st.session_state.nama = ""
            st.session_state.jenis_kelamin = "Laki-laki"
            st.session_state.umur = 30
            st.session_state.berat_badan = 60.0
            st.session_state.tinggi_badan = 160.0
            st.session_state.level_aktivitas = "Sedang"
            st.session_state.imt = None
            st.session_state.status_imt = None
            st.session_state.bmr = None
            st.session_state.tee = None
            st.session_state.rekomendasi_menu = None
            st.session_state.inference_logs = None
            
            # Clear query parameters
            clear_query_params()
            
            # Redirect to home or consultation
            st.session_state.page = "Konsultasi"
            st.rerun()



# ==============================================================================
# FOOTER
# ==============================================================================
st.markdown("---")
st.markdown("<p class='footer-text'>Sistem Pakar Diet Diabetes Mellitus | Metode Forward Chaining | Project Akhir Sistem Berbasis Pengetahuan</p>", unsafe_allow_html=True)

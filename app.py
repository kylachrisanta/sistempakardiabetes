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
    .custom-card {
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 15px rgba(15, 118, 110, 0.06);
        border: 1px solid #E6F4F0;
        margin-bottom: 18px;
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

    /* Style for st.radio horizontal container */
    div[data-testid="stRadio"] > div {
        display: flex !important;
        flex-direction: row !important;
        justify-content: center !important;
        gap: 15px !important;
        background-color: #FFFFFF !important;
        padding: 10px 15px !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 12px rgba(15, 118, 110, 0.05) !important;
        border: 1px solid #E6F4F0 !important;
        margin-bottom: 25px !important;
        width: 100% !important;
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
        color: #4B5563 !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
        cursor: pointer !important;
        transition: all 0.2s ease-in-out !important;
    }

    /* Hover effect */
    div[data-testid="stRadio"] label:hover {
        background-color: #E6F4F0 !important;
        color: #0F766E !important;
    }

    /* Active/Checked state using :has() */
    div[data-testid="stRadio"] label:has(input:checked) {
        background-color: #0F766E !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        box-shadow: 0 2px 6px rgba(15, 118, 110, 0.2) !important;
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# 4. BASIS PENGETAHUAN DATA MAKANAN
# ==============================================================================
data_makanan = [
    {"id":1,"nama":"Beras Merah","kategori":"Makanan Berat","kalori":218,"karbohidrat":77.6,"lemak":1.8,"protein":7.5,"gula":0},
    {"id":2,"nama":"Buah Apel","kategori":"Buah","kalori":208,"karbohidrat":55.2,"lemak":0.8,"protein":1.2,"gula":41.6},
    {"id":3,"nama":"Buah Belimbing","kategori":"Buah","kalori":31,"karbohidrat":6.73,"lemak":0.33,"protein":1.04,"gula":3.98},
    {"id":4,"nama":"Buah Kiwi","kategori":"Buah","kalori":244,"karbohidrat":58.8,"lemak":2,"protein":4.4,"gula":36},
    {"id":5,"nama":"Buah Nanas","kategori":"Buah","kalori":50,"karbohidrat":13.1,"lemak":0.1,"protein":0.5,"gula":9.9},
    {"id":6,"nama":"Buah Pepaya","kategori":"Buah","kalori":43,"karbohidrat":10.82,"lemak":0.26,"protein":0.47,"gula":7.82},
    {"id":7,"nama":"Bubur Kacang Hijau","kategori":"Makanan Berat","kalori":108,"karbohidrat":17.76,"lemak":3.06,"protein":3.54,"gula":5.67},
    {"id":8,"nama":"Ikan Salmon Panggang","kategori":"Makanan Berat","kalori":171,"karbohidrat":0.41,"lemak":3.96,"protein":27.3,"gula":0.09},
    {"id":9,"nama":"Ikan Tuna Panggang","kategori":"Makanan Berat","kalori":153,"karbohidrat":0.41,"lemak":3.96,"protein":27.3,"gula":0.09},
    {"id":10,"nama":"Jagung","kategori":"Makanan Ringan","kalori":96,"karbohidrat":21,"lemak":1.5,"protein":3.4,"gula":4.5},
    {"id":11,"nama":"Kacang Merah","kategori":"Makanan Ringan","kalori":336,"karbohidrat":59.5,"lemak":1.7,"protein":23.1,"gula":0},
    {"id":12,"nama":"Kacang Tanah","kategori":"Makanan Ringan","kalori":570,"karbohidrat":21,"lemak":48,"protein":25,"gula":0},
    {"id":13,"nama":"Mentimun","kategori":"Makanan Ringan","kalori":45,"karbohidrat":3.63,"lemak":0.11,"protein":0.65,"gula":1.67},
    {"id":14,"nama":"Sayur Bayam","kategori":"Makanan Berat","kalori":74,"karbohidrat":6.81,"lemak":4.16,"protein":5.33,"gula":0.4},
    {"id":15,"nama":"Sayur Brokoli","kategori":"Makanan Berat","kalori":34,"karbohidrat":6.6,"lemak":0.4,"protein":2.8,"gula":1.7},
    {"id":16,"nama":"Sayur Kubis/Kol","kategori":"Makanan Berat","kalori":25,"karbohidrat":5.8,"lemak":0.1,"protein":1.28,"gula":3.2},
    {"id":17,"nama":"Sayur Sawi Hijau","kategori":"Makanan Berat","kalori":56,"karbohidrat":6.4,"lemak":2.98,"protein":2.73,"gula":0.52},
    {"id":18,"nama":"Sayur Sawi Putih","kategori":"Makanan Berat","kalori":55,"karbohidrat":2.43,"lemak":0.19,"protein":1.2,"gula":0},
    {"id":19,"nama":"Susu Bear Brand","kategori":"Susu","kalori":120,"karbohidrat":9,"lemak":7,"protein":6,"gula":0},
    {"id":20,"nama":"Tahu","kategori":"Makanan Berat","kalori":240,"karbohidrat":2.4,"lemak":18.8,"protein":32.7,"gula":0},
    {"id":21,"nama":"Telur Rebus","kategori":"Makanan Berat","kalori":288,"karbohidrat":2.24,"lemak":21.12,"protein":25.04,"gula":8.35},
    {"id":22,"nama":"Tempe","kategori":"Makanan Berat","kalori":193,"karbohidrat":38.3,"lemak":2.2,"protein":64.3,"gula":0},
    {"id":23,"nama":"Tomat","kategori":"Buah","kalori":72,"karbohidrat":15.6,"lemak":0.8,"protein":3.6,"gula":10.4},
    {"id":24,"nama":"Wortel","kategori":"Makanan Ringan","kalori":41,"karbohidrat":9.6,"lemak":0.2,"protein":0.9,"gula":4.7}
]

df_makanan = pd.DataFrame(data_makanan)

# ==============================================================================
# 5. RULE BASE FORWARD CHAINING
# ==============================================================================
rules_description = {
    "Rule 1": "IF makanan berat belum masuk ke dalam jadwal makan THEN masukkan makanan berat.",
    "Rule 2": "IF makanan berat sudah masuk ke dalam jadwal makan THEN masukkan makanan lain selain makanan berat.",
    "Rule 3": "IF jadwal makan adalah makan siang THEN masukkan makanan lain selain susu.",
    "Rule 4": "IF kalori per jadwal makan melebihi ambang batas toleransi kalori THEN pindah ke jadwal makan berikutnya."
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
        bmr = 66 + (13.7 * berat_badan) + (5 * tinggi_badan) - (6.8 * umur)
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
        makanan_berat_terpilih = False
        toleransi_kalori = target_kalori + 50.0
        
        iterasi = 1
        keep_looping = True
        
        while keep_looping:
            # Rule 4: Cek apakah kalori saat ini sudah melebihi target
            if current_calories >= target_kalori:
                logs.append(f"   <span class='trace-rule'>[Rule 4 Terpicu]</span> Kalori saat ini ({current_calories:.1f} kkal) telah mencapai/melebihi target kalori ({target_kalori:.1f} kkal). Menghentikan pencarian menu {jadwal}.")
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
                        
                    # 3. Rule 3: Makan Siang tidak boleh mengandung Susu
                    if jadwal == "Makan Siang" and item['kategori'] == "Susu":
                        # Log Rule 3 diabaikan/dilewati
                        if iterasi == 1 and not fallback_mode:
                            logs.append(f"   <span class='trace-rule'>[Rule 3 Terpicu]</span> Melewati '{item['nama']}' (kategori Susu) karena jadwal makan siang.")
                        continue
                    
                    # Cek Rule 1 & Rule 2
                    # Rule 1: Makanan berat belum terpilih -> Prioritaskan Makanan Berat
                    if not makanan_berat_terpilih:
                        if item['kategori'] == "Makanan Berat":
                            # Cek toleransi kalori
                            if current_calories + item['kalori'] <= toleransi_kalori:
                                # Aksi
                                selected_items.append(item)
                                current_calories += item['kalori']
                                makanan_terpilih_hari_ini.add(item['id'])
                                makanan_berat_terpilih = True
                                kandidat_ditemukan = True
                                logs.append(f"   <span class='trace-rule'>[Rule 1 Terpicu]</span> Makanan berat belum terpilih. Memasukkan <span class='trace-success'>'{item['nama']}' ({item['kalori']} kkal)</span>. Total Kalori: {current_calories:.1f} kkal.")
                                break # Keluar dari loop item untuk mengevaluasi status berikutnya
                    
                    # Rule 2: Makanan berat sudah terpilih -> Pilih selain Makanan Berat
                    else:
                        if item['kategori'] != "Makanan Berat":
                            # Cek toleransi kalori
                            if current_calories + item['kalori'] <= toleransi_kalori:
                                # Aksi
                                selected_items.append(item)
                                current_calories += item['kalori']
                                makanan_terpilih_hari_ini.add(item['id'])
                                kandidat_ditemukan = True
                                logs.append(f"   <span class='trace-rule'>[Rule 2 Terpicu]</span> Makanan berat sudah terpilih. Memasukkan makanan penunjang <span class='trace-success'>'{item['nama']}' ({item['kalori']} kkal)</span>. Total Kalori: {current_calories:.1f} kkal.")
                                break # Keluar dari loop item untuk mengevaluasi status berikutnya
                
            # Jika dalam loop tidak menemukan kandidat makanan apa pun yang muat dalam toleransi kalori
            if not kandidat_ditemukan:
                logs.append(f"   <span class='trace-info'>[Info] Tidak ada makanan lain yang memenuhi aturan dan batasan kalori ({toleransi_kalori:.1f} kkal).</span>")
                keep_looping = False
            
            iterasi += 1
            if iterasi > 10:  # Safety break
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
# 10. HEADER DAN NAVIGASI HORIZONTAL
# ==============================================================================
# Global Header
st.markdown('<h1 class="main-title">Rekomendasi Menu Diet Penderita Diabetes Mellitus<br/>Berdasarkan Kebutuhan Kalori Harian</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Menggunakan Metode Forward Chaining</p>', unsafe_allow_html=True)

# Page Mapping
page_to_nav = {
    "Beranda": "🏠 Beranda",
    "Konsultasi": "🩺 Konsultasi Diet Diabetes",
    "Hasil": "📊 Hasil Rekomendasi",
    "Basis Pengetahuan": "📚 Basis Pengetahuan"
}
nav_to_page = {v: k for k, v in page_to_nav.items()}

nav_options = [
    "🏠 Beranda",
    "🩺 Konsultasi Diet Diabetes",
    "📊 Hasil Rekomendasi",
    "📚 Basis Pengetahuan"
]

# Find current index based on session state page
current_nav = page_to_nav.get(st.session_state.page, "🏠 Beranda")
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
    st.rerun()

# ==============================================================================
# 11. HALAMAN BERANDA
# ==============================================================================
if st.session_state.page == "Beranda":
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown(f"""
        <div class="custom-card">
            <div class="card-title">📖 Deskripsi Aplikasi</div>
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
            <div class="card-title">ℹ️ Informasi Singkat Parameter Tubuh</div>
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
        
    with col2:
        st.markdown("""
        <div class="custom-card" style="text-align: center;">
            <div class="card-title" style="justify-content: center;">🔄 Cara Kerja Sistem</div>
            <div class="flow-container">
                <div class="flow-step">Input Data Pengguna (Antropometri)</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step">Hitung IMT & Tentukan Status Gizi</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step">Hitung Nilai BMR (Harris-Benedict)</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step">Hitung Nilai TEE (Kebutuhan Kalori)</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step">Forward Chaining (Evaluasi Rule 1-4)</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step" style="background-color: #D1FAE5; border-color: #A7F3D0; color: #047857;">Rekomendasi Menu Makanan Sehat</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Button to go to consultation page
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Mulai Konsultasi Diet 🩺", use_container_width=True, type="primary"):
            st.session_state.page = "Konsultasi"
            st.rerun()

# ==============================================================================
# 12. HALAMAN KONSULTASI
# ==============================================================================
elif st.session_state.page == "Konsultasi":
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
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
            
            submit_button = st.form_submit_button("Proses Konsultasi 🚀", use_container_width=True)
            
        st.markdown('</div>', unsafe_allow_html=True)
        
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
                st.rerun()

    with col2:
        st.markdown("""
        <div class="custom-card">
            <div class="card-title">🏃 Penjelasan Level Aktivitas</div>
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
            <div class="card-title">👤 Data Profil Pengguna</div>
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
        st.markdown("<h3 style='margin-bottom:10px;'>📊 Metrik Status Kesehatan & Kalori</h3>", unsafe_allow_html=True)
        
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
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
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
            
        st.markdown("</div>", unsafe_allow_html=True)
        
        # 4. Hasil Susunan Menu Makanan Sehat
        st.markdown("<h3 style='margin-bottom:10px;'>🍽️ Susunan Menu Makanan Hasil Inferensi</h3>", unsafe_allow_html=True)
        
        for jadwal in ["Sarapan", "Makan Siang", "Makan Malam"]:
            st.markdown(f"<div class='custom-card'>", unsafe_allow_html=True)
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
                <div style="background-color: #F8FAFC; padding: 12px; border-radius: 8px; border: 1px dashed #CBD5E1; margin-top: 10px;">
                    <span style="font-weight:600; color:#0F766E;">Total Nutrisi Menu {jadwal}:</span>
                    <span style="margin-left: 15px;">🔥 Kalori: <b>{jadwal_data['total_kalori']} kkal</b></span> | 
                    <span style="margin-left: 10px;">🌾 Karbohidrat: <b>{jadwal_data['total_karbohidrat']} g</b></span> | 
                    <span style="margin-left: 10px;">🥩 Protein: <b>{jadwal_data['total_protein']} g</b></span> | 
                    <span style="margin-left: 10px;">🧈 Lemak: <b>{jadwal_data['total_lemak']} g</b></span> | 
                    <span style="margin-left: 10px;">🍬 Gula: <b>{jadwal_data['total_gula']} g</b></span>
                </div>
                """, unsafe_allow_html=True)
                
            st.markdown("</div>", unsafe_allow_html=True)
            
        # 5. Inference Trace (Log Forward Chaining)
        with st.expander("🔍 Lihat Alur Pelacakan Aturan (Trace Forward Chaining)"):
            st.markdown("<div class='trace-container'>", unsafe_allow_html=True)
            for line in st.session_state.inference_logs:
                st.markdown(f"<div class='trace-line'>{line}</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)
            
        # 6. Kesimpulan & Penutup
        st.markdown(f"""
        <div class="custom-card" style="border-left: 5px solid #0F766E; background-color: #F0FDFA;">
            <div class="card-title" style="color: #0F766E;">📝 Kesimpulan</div>
            <div class="card-content" style="color: #0F766E; font-weight: 500;">
                Berdasarkan data tubuh dan tingkat aktivitas yang dimasukkan, sistem menghitung IMT, BMR dan TEE untuk menentukan kebutuhan energi harian. Selanjutnya metode Forward Chaining digunakan untuk menyusun menu makanan sehat berdasarkan aturan dan pembatasan kalori sehingga menghasilkan rekomendasi menu yang sesuai bagi penderita Diabetes Mellitus.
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
            
            # Redirect to home or consultation
            st.session_state.page = "Konsultasi"
            st.rerun()

# ==============================================================================
# 14. HALAMAN BASIS PENGETAHUAN
# ==============================================================================
elif st.session_state.page == "Basis Pengetahuan":
    tab1, tab2, tab3 = st.tabs(["🍎 Data Kandungan Makanan", "📑 Rule Base (Aturan)", "🔄 Alur Inferensi Sistem"])
    
    with tab1:
        st.markdown("""
        <div class="custom-card">
            <div class="card-title">🥗 Daftar Bahan Makanan & Informasi Gizi (Per Porsi/Sajian)</div>
            <div class="card-content">
                Berikut adalah 24 bahan makanan sehat yang dirujuk oleh sistem pakar untuk menyusun menu diet penderita diabetes.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.dataframe(df_makanan, use_container_width=True, hide_index=True)
        
    with tab2:
        st.markdown("""
        <div class="custom-card">
            <div class="card-title">📜 Daftar Aturan Sistem Pakar (Rule Base)</div>
            <div class="card-content">
                Aturan-aturan berikut merupakan representasi logika yang diadaptasi langsung dari penelitian jurnal utama:
                <br/><br/>
                <table style="width:100%; border-collapse:collapse;">
                    <tr style="background-color:#E6F4F0; border-bottom:2px solid #0F766E;">
                        <th style="padding:10px; text-align:left; width:15%; color:#0F766E;">Nama Aturan</th>
                        <th style="padding:10px; text-align:left; color:#0F766E;">Premis (IF) & Konklusi (THEN)</th>
                    </tr>
                    <tr style="border-bottom:1px solid #E6F4F0;">
                        <td style="padding:12px; font-weight:600; color:#0F766E;">Rule 1</td>
                        <td style="padding:12px;"><b>IF</b> makanan berat belum masuk ke dalam jadwal makan<br/><b>THEN</b> masukkan makanan berat.</td>
                    </tr>
                    <tr style="border-bottom:1px solid #E6F4F0;">
                        <td style="padding:12px; font-weight:600; color:#0F766E;">Rule 2</td>
                        <td style="padding:12px;"><b>IF</b> makanan berat sudah masuk ke dalam jadwal makan<br/><b>THEN</b> masukkan makanan lain selain makanan berat.</td>
                    </tr>
                    <tr style="border-bottom:1px solid #E6F4F0;">
                        <td style="padding:12px; font-weight:600; color:#0F766E;">Rule 3</td>
                        <td style="padding:12px;"><b>IF</b> jadwal makan adalah makan siang<br/><b>THEN</b> masukkan makanan lain selain susu.</td>
                    </tr>
                    <tr>
                        <td style="padding:12px; font-weight:600; color:#0F766E;">Rule 4</td>
                        <td style="padding:12px;"><b>IF</b> kalori per jadwal makan melebihi ambang batas toleransi kalori<br/><b>THEN</b> pindah ke jadwal makan berikutnya.</td>
                    </tr>
                </table>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with tab3:
        st.markdown("""
        <div class="custom-card">
            <div class="card-title">🛠️ Alur Penelusuran Inferensi (Forward Chaining Flow)</div>
            <div class="card-content">
                Forward Chaining dimulai dari fakta masukan pengguna, melakukan serangkaian perhitungan antropometri, hingga menarik kesimpulan berupa menu diet:
            </div>
            <div class="flow-container" style="margin-top:25px;">
                <div class="flow-step">Fakta Masukan: Nama, Umur, Berat, Tinggi, Jenis Kelamin, Aktivitas</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step">Perhitungan IMT & Klasifikasi Status Gizi</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step">Penghitungan BMR (Rumus Harris-Benedict)</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step">Penghitungan Target Energi Harian (TEE)</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step">Pembagian Target Porsi Sesi Makan (30% - 40% - 30%)</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step" style="background-color: #FEF3C7; border-color: #FCD34D; color: #92400E;">Evaluasi Rule 3: Eliminasi Susu pada Sesi Makan Siang</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step" style="background-color: #FEF3C7; border-color: #FCD34D; color: #92400E;">Evaluasi Rule 1: Masukkan 1 Porsi Makanan Berat Pertama</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step" style="background-color: #FEF3C7; border-color: #FCD34D; color: #92400E;">Evaluasi Rule 2: Masukkan Makanan Pelengkap (Buah, Ringan, dll)</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step" style="background-color: #FEF3C7; border-color: #FCD34D; color: #92400E;">Evaluasi Rule 4: Stop Menu saat Energi Mencapai Target + Toleransi (+50 kkal)</div>
                <div class="flow-arrow">↓</div>
                <div class="flow-step" style="background-color: #D1FAE5; border-color: #A7F3D0; color: #047857;">Goal Terpenuhi: Rekomendasi Menu Sarapan, Makan Siang, & Malam</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==============================================================================
# FOOTER
# ==============================================================================
st.markdown("---")
st.markdown("<p class='footer-text'>Sistem Pakar Diet Diabetes Mellitus | Metode Forward Chaining | Project Akhir Sistem Berbasis Pengetahuan</p>", unsafe_allow_html=True)

import streamlit as st

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Moon Phase Analyzer",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background-color: #10091F;
    color: #F8F3FF;
}

/* MAIN CONTENT */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #17102B;
    border-right: 1px solid #382653;
}

/* HERO */
.hero {
    background: linear-gradient(
        120deg,
        #32165C,
        #6842A0,
        #906CC5
    );
    padding: 48px;
    border-radius: 24px;
    border-left: 9px solid #D5B5FF;
    margin-bottom: 40px;
}

.hero h1 {
    color: white;
    font-size: 48px;
    font-weight: 800;
}

.hero p {
    color: #F0E5FF;
    font-size: 18px;
}

/* SECTION */
.section-title {
    font-size: 29px;
    font-weight: 800;
    color: #FFFFFF;
    margin-top: 25px;
}

/* CARDS */
.stat-card {
    background: #211936;
    border: 1px solid #493568;
    padding: 25px;
    border-radius: 18px;
    min-height: 130px;
}

.stat-label {
    color: #CBB9E8;
    font-size: 15px;
}

.stat-value {
    color: white;
    font-size: 32px;
    font-weight: 700;
    margin-top: 12px;
}

/* INFO */
.info-box {
    background: #211936;
    border-left: 4px solid #A77AE0;
    padding: 22px;
    border-radius: 12px;
    color: #E8DDF7;
    margin-top: 20px;
}

/* DIVIDER */
hr {
    border-color: #493568;
}

/* RADIO */
.stRadio label {
    color: #E8DDF7 !important;
}

/* FOOTER */
.footer {
    color: #A995C9;
    text-align: center;
    padding: 35px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR MENU
# ==========================================

with st.sidebar:

    st.markdown("## 🌙 Menu Proyek")

    st.markdown(
        "<p style='color:#A995C9'>Moon Phase Project</p>",
        unsafe_allow_html=True
    )

    st.write("Pilih bagian:")

    menu = st.radio(
        "Navigasi",
        [
            "Ringkasan",
            "Algoritma & Source Code",
            "GUI & Simulasi",
            "Data & Analisis",
            "Flowchart & Sistem",
            "Laporan & Dokumentasi"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### 👥 Tim Kelompok")

    st.markdown("""
    - Anggota 1 — Ketua Kelompok
    - Anggota 2 — Anggota
    - Anggota 3 — Anggota
    - Anggota 4 — Anggota
    """)

    st.divider()

    st.markdown(
        "<p style='color:#A995C9'>Astronomy Project • 2026</p>",
        unsafe_allow_html=True
    )


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown("""
<div class="hero">

    <p>✦ BIDANG ASTRONOMI • MOON PHASE PROJECT ✦</p>

    <h1>🌙 Moon Phase Analyzer</h1>

    <p>
    Mengenal fase bulan, perubahan bentuk bulan,
    dan fenomena astronomi.
    </p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# PAGE 1: RINGKASAN
# ==========================================

if menu == "Ringkasan":

    st.markdown(
        '<div class="section-title">00 &nbsp; Ringkasan Proyek</div>',
        unsafe_allow_html=True
    )

    st.caption("Gambaran singkat isi dan fitur yang tersedia.")

    st.write("""
    Proyek Moon Phase merupakan aplikasi berbasis web
    yang dirancang untuk mengenalkan fase-fase bulan,
    memahami perubahan penampakan bulan, serta
    mempelajari fenomena astronomi.
    """)

    st.write("")

    # STATISTICS
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-label">Jumlah Fase Bulan</div>
            <div class="stat-value">—</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-label">Siklus Bulan</div>
            <div class="stat-value">—</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-label">Data Astronomi</div>
            <div class="stat-value">—</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.markdown(
        '<div class="section-title">01 &nbsp; Isi Aplikasi</div>',
        unsafe_allow_html=True
    )

    st.markdown("### 01 · Algoritma & Source Code")
    st.caption("Penjelasan algoritma dan kode program.")

    st.markdown("### 02 · GUI & Simulasi")
    st.caption("Tampilan antarmuka dan simulasi fase bulan.")

    st.markdown("### 03 · Data & Analisis")
    st.caption("Pengolahan data dan visualisasi informasi bulan.")

    st.markdown("### 04 · Flowchart & Sistem")
    st.caption("Alur kerja dan rancangan sistem aplikasi.")

    st.markdown("### 05 · Laporan & Dokumentasi")
    st.caption("Dokumentasi dan hasil pengerjaan proyek.")

    st.markdown("""
    <div class="info-box">
    🌙 Website ini merupakan halaman utama proyek
    Moon Phase. Informasi dan fitur lainnya akan
    dikembangkan secara bertahap.
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# PAGE 2: SOURCE CODE
# ==========================================

elif menu == "Algoritma & Source Code":

    st.markdown("## 01 · Algoritma & Source Code")

    st.caption("Tempat penjelasan algoritma dan kode program.")

    st.info("Materi algoritma dan source code akan ditambahkan di sini.")


# ==========================================
# PAGE 3: GUI & SIMULATION
# ==========================================

elif menu == "GUI & Simulasi":

    st.markdown("## 02 · GUI & Simulasi")

    st.caption("Tempat tampilan antarmuka dan simulasi.")

    st.info("Simulasi Moon Phase akan ditambahkan di sini.")


# ==========================================
# PAGE 4: DATA & ANALYSIS
# ==========================================

elif menu == "Data & Analisis":

    st.markdown("## 03 · Data & Analisis")

    st.caption("Tempat pengolahan dan analisis data.")

    st.info("Data dan analisis akan ditambahkan di sini.")


# ==========================================
# PAGE 5: FLOWCHART & SYSTEM
# ==========================================

elif menu == "Flowchart & Sistem":

    st.markdown("## 04 · Flowchart & Sistem")

    st.caption("Tempat diagram alur dan rancangan sistem.")

    st.info("Flowchart dan sistem akan ditambahkan di sini.")


# ==========================================
# PAGE 6: REPORT & DOCUMENTATION
# ==========================================

elif menu == "Laporan & Dokumentasi":

    st.markdown("## 05 · Laporan & Dokumentasi")

    st.caption("Tempat laporan dan dokumentasi proyek.")

    st.info("Dokumentasi proyek akan ditambahkan di sini.")


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    ✦ MOON PHASE PROJECT ✦
    <p>Explore • Discover • Understand</p>
    Astronomy Project • 2026
</div>
""", unsafe_allow_html=True)

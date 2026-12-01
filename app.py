import streamlit as st

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="VIDENICHI MOON PHASE",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #10091F, #211338);
    color: #FFFFFF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

[data-testid="stSidebar"] {
    background-color: #180F2B;
    border-right: 1px solid #493568;
}

.hero {
    background: linear-gradient(120deg, #32165C, #6842A0, #9873C9);
    padding: 55px 45px;
    border-radius: 25px;
    border-left: 8px solid #D5B5FF;
    margin-bottom: 35px;
}

.hero h1 {
    color: white;
    font-size: 48px;
    font-weight: 800;
}

.hero p {
    color: #F0E5FF;
    font-size: 17px;
}

.section-title {
    font-size: 27px;
    font-weight: bold;
    color: #E4CEFF;
    margin-top: 30px;
}

.stat-card {
    background: #281B3F;
    border: 1px solid #634787;
    border-radius: 18px;
    padding: 24px;
    min-height: 125px;
}

.stat-card p {
    color: #CBB5E9;
}

.stat-card h2 {
    color: white;
    font-size: 30px;
}

.info-card {
    background: #241837;
    border: 1px solid #493568;
    border-radius: 16px;
    padding: 22px;
    min-height: 140px;
}

.info-card h3 {
    color: #DCC4FF;
}

.info-card p {
    color: #D9CDE8;
}

.footer {
    text-align: center;
    color: #A995C9;
    padding: 35px;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown("## 🌙 VIDENICHI")
    st.caption("MOON PHASE PROJECT")

    st.divider()

    st.markdown("### ✦ EXPLORE")

    menu = st.radio(
        "Navigation",
        [
            "Moon Overview",
            "Lunar Phases",
            "Lunar Calendar",
            "Moon Simulator",
            "Astronomy & Theory",
            "Algorithm & Coding",
            "System Design",
            "Our Team",
            "Documentation"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### ✦ PROJECT")
    st.caption("VIDENICHI MOON PHASE")
    st.caption("Astronomy Project • 2026")

# =====================================
# HEADER
# =====================================

st.markdown("""
<div class="hero">
    <p>✦ ASTRONOMY PROJECT • LUNAR EXPLORATION ✦</p>
    <h1>🌙 VIDENICHI MOON PHASE</h1>
    <p>
    Explore the Beauty and Science of the Moon.
    Discover its phases, cycles, and mysteries.
    </p>
</div>
""", unsafe_allow_html=True)

# =====================================
# MOON OVERVIEW
# =====================================

if menu == "Moon Overview":

    st.markdown(
        '<div class="section-title">✦ Moon Overview</div>',
        unsafe_allow_html=True
    )

    st.write("""
    Welcome to VIDENICHI MOON PHASE!

    This website is an astronomy project designed
    to explore lunar phases, understand the Moon's
    cycle, and discover interesting facts about
    Earth's natural satellite.
    """)

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="stat-card">
            <p>Number of Lunar Phases</p>
            <h2>8</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-card">
            <p>Average Lunar Cycle</p>
            <h2>29.5 Days</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-card">
            <p>Project Status</p>
            <h2>Developing</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">✦ Discover the Moon</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="info-card">
            <h3>🌑 Lunar Phases</h3>
            <p>Explore the eight main phases of the Moon.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <h3>📅 Lunar Calendar</h3>
            <p>Explore the changing lunar cycle.</p>
        </div>
        """, unsafe_allow_html=True)

    c3, c4 = st.columns(2)

    with c3:
        st.markdown("""
        <div class="info-card">
            <h3>🌌 Moon Simulator</h3>
            <p>Discover how the Moon changes appearance.</p>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div class="info-card">
            <h3>🔭 Astronomy & Theory</h3>
            <p>Learn the science behind lunar phases.</p>
        </div>
        """, unsafe_allow_html=True)

# =====================================
# OTHER PAGES
# =====================================

elif menu == "Lunar Phases":
    st.header("🌑 Lunar Phases")
    st.info("Lunar phase information will be added here.")

elif menu == "Lunar Calendar":
    st.header("📅 Lunar Calendar")
    st.info("Lunar calendar will be added here.")

elif menu == "Moon Simulator":
    st.header("🌌 Moon Simulator")
    st.info("Moon simulation will be added here.")

elif menu == "Astronomy & Theory":
    st.header("🔭 Astronomy & Theory")
    st.info("Astronomy materials will be added here.")

elif menu == "Algorithm & Coding":
    st.header("💻 Algorithm & Coding")
    st.info("Algorithms and source code will be added here.")

elif menu == "System Design":
    st.header("⚙️ System Design")
    st.info("System design and flowchart will be added here.")

elif menu == "Our Team":
    st.header("👥 Our Team")
    st.info("Group member information will be added here.")

elif menu == "Documentation":
    st.header("📄 Documentation")
    st.info("Project documentation will be added here.")

# =====================================
# FOOTER
# =====================================

st.markdown("""
<div class="footer">
    ✦ VIDENICHI MOON PHASE ✦
    <p>Explore • Discover • Understand</p>
    <p>Astronomy Project 2026</p>
</div>
""", unsafe_allow_html=True)

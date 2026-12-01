import streamlit as st

st.set_page_config(
    page_title="VIDENICHI MOON PHASE",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# STYLE
# =====================================

st.markdown("""
<style>
.stApp {
    background: #100B1D;
    color: #F5EEFF;
}

.block-container {
    max-width: 1400px;
    padding: 3.5rem 3rem 5rem 3rem;
}

[data-testid="stSidebar"] {
    background: #191128;
    border-right: 1px solid #39284F;
}

[data-testid="stSidebar"] .block-container {
    padding: 2rem 1.2rem;
}

.stRadio > div {
    gap: 14px;
}

.stRadio label {
    padding: 8px 10px;
    border-radius: 10px;
}

.hero {
    background: linear-gradient(120deg, #26163E, #49306A, #7653A0);
    border: 1px solid #8A6AB3;
    border-radius: 25px;
    padding: 45px;
    min-height: 280px;
    margin-bottom: 45px;
}

.hero h1 {
    font-size: 43px;
    color: white;
    line-height: 1.2;
}

.hero p {
    color: #E2D4F5;
    font-size: 17px;
}

.eyebrow {
    color: #D5B9FF;
    letter-spacing: 3px;
    font-size: 12px;
    font-weight: bold;
}

.section-heading {
    color: #E7D5FF;
    font-size: 25px;
    font-weight: bold;
    margin: 35px 0 20px 0;
}

.feature {
    background: #211733;
    border: 1px solid #49345F;
    border-radius: 18px;
    padding: 25px;
    min-height: 155px;
    margin-bottom: 15px;
}

.feature h3 {
    color: #E6D4FF;
}

.feature p {
    color: #C8B8DC;
}

.footer {
    text-align: center;
    color: #9D89B7;
    padding: 45px 0 15px 0;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR NAVIGATION
# =====================================

with st.sidebar:
    st.markdown("# 🌙 VIDENICHI")
    st.caption("MOON PHASE PROJECT")

    st.markdown("---")
    st.caption("DISCOVER")

    menu = st.radio(
        "Navigation",
        [
            "⌂  Home",
            "🌘  Moon Phases",
            "📅  Lunar Calendar",
            "🌌  Moon Simulator",
            "🔭  Explore Astronomy",
            "💻  Project & Coding",
            "👥  Our Team"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.caption("EXPLORE THE MOON")
    st.caption("Astronomy Project · 2026")

# =====================================
# HOME
# =====================================

if menu == "⌂  Home":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">ASTRONOMY • LUNAR EXPLORATION</div>
        <h1>Discover the Beauty<br>of the Moon.</h1>
        <p>
        Explore lunar phases, understand the Moon's
        journey, and discover the science of our
        natural satellite.
        </p>
        <div style="font-size:55px; margin-top:15px;">
        🌙 ✦
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">✦ Explore the Universe</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2, gap="large")

    with c1:
        st.markdown("""
        <div class="feature">
        <h3>🌘 Moon Phases</h3>
        <p>Discover the different appearances of the Moon
        throughout its lunar cycle.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature">
        <h3>🌌 Moon Simulator</h3>
        <p>Explore how the Moon changes its appearance
        during its orbit.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature">
        <h3>💻 Project & Coding</h3>
        <p>Learn about the algorithms and development
        behind this project.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="feature">
        <h3>📅 Lunar Calendar</h3>
        <p>Explore dates and information about
        the lunar cycle.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature">
        <h3>🔭 Explore Astronomy</h3>
        <p>Learn interesting scientific facts
        about the Moon and space.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature">
        <h3>👥 Our Team</h3>
        <p>Meet the people behind
        VIDENICHI MOON PHASE.</p>
        </div>
        """, unsafe_allow_html=True)

# =====================================
# OTHER PAGES
# =====================================

elif menu == "🌘  Moon Phases":
    st.title("🌘 Moon Phases")
    st.write("Discover the eight main phases of the Moon.")
    st.info("Moon phase content will be developed here.")

elif menu == "📅  Lunar Calendar":
    st.title("📅 Lunar Calendar")
    st.write("Explore the lunar calendar.")
    st.info("Calendar feature will be developed here.")

elif menu == "🌌  Moon Simulator":
    st.title("🌌 Moon Simulator")
    st.write("Explore the movement and appearance of the Moon.")
    st.info("Moon simulator will be developed here.")

elif menu == "🔭  Explore Astronomy":
    st.title("🔭 Explore Astronomy")
    st.write("Discover astronomy concepts and lunar science.")
    st.info("Astronomy materials will be added here.")

elif menu == "💻  Project & Coding":
    st.title("💻 Project & Coding")
    st.write("Explore the algorithm and source code.")
    st.info("Project documentation will be added here.")

elif menu == "👥  Our Team":
    st.title("👥 Our Team")
    st.write("Meet the members of VIDENICHI MOON PHASE.")
    st.info("Team information will be added here.")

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

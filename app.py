import streamlit as st

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Moon Phase | Explore the Moon",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: linear-gradient(
        135deg,
        #10091F,
        #1B1033,
        #241344
    );
    color: #FFFFFF;
}

/* HIDE STREAMLIT HEADER */
header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* MAIN CONTAINER */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* HERO SECTION */
.hero {
    background: linear-gradient(
        120deg,
        #241344,
        #56358B,
        #8060B5
    );
    padding: 65px 50px;
    border-radius: 25px;
    border: 1px solid #A98ADD;
    box-shadow: 0 10px 40px rgba(130, 90, 200, 0.2);
    text-align: center;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 58px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero p {
    color: #E9DDFB;
    font-size: 19px;
}

/* SECTION TITLE */
.section-title {
    color: #D8BFFF;
    font-size: 27px;
    font-weight: bold;
    margin-top: 35px;
}

/* INFO CARDS */
.info-card {
    background: linear-gradient(
        145deg,
        #24183C,
        #38245B
    );
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #654A91;
    min-height: 150px;
}

.info-card h3 {
    color: #D8BFFF;
    font-size: 20px;
}

.info-card p {
    color: #E8DDF7;
    font-size: 15px;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #A995C9;
    font-size: 13px;
    padding: 30px;
}

/* BUTTON */
.stButton button {
    background-color: #8060B5;
    color: white;
    border-radius: 12px;
    border: 1px solid #C8A2F5;
}

.stButton button:hover {
    background-color: #A17AD5;
    color: white;
    border: 1px solid white;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# HERO / HEADER
# =====================================

st.markdown("""
<div class="hero">

    <p>✦ ASTRONOMY • LUNAR EXPLORATION ✦</p>

    <h1>🌙 MOON PHASE</h1>

    <p>
        Explore the Beauty and Mystery of the Moon
    </p>

</div>
""", unsafe_allow_html=True)


# =====================================
# WELCOME SECTION
# =====================================

st.markdown("""
<div class="section-title">
    ✦ Welcome to Moon Phase
</div>
""", unsafe_allow_html=True)

st.markdown("""
<p style="color:#D8C9EC; font-size:16px;">
Discover the fascinating world of the Moon.
Explore its beauty, understand its phases,
and learn more about our natural satellite.
</p>
""", unsafe_allow_html=True)


# =====================================
# EXPLORE SECTION
# =====================================

st.markdown("""
<div class="section-title">
    ✦ Explore Our Website
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card">
        <h3>🌑 Moon Information</h3>
        <p>
        Discover interesting information
        about the Moon and its characteristics.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h3>🌙 Lunar Phases</h3>
        <p>
        Explore the different phases
        of the Moon throughout its cycle.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

col3, col4 = st.columns(2)

with col3:
    st.markdown("""
    <div class="info-card">
        <h3>📅 Moon Calendar</h3>
        <p>
        Discover the lunar calendar
        and the changing appearance of the Moon.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="info-card">
        <h3>🔭 Astronomy</h3>
        <p>
        Learn more about astronomy
        and the relationship between Earth and Moon.
        </p>
    </div>
    """, unsafe_allow_html=True)


# =====================================
# FOOTER
# =====================================

st.markdown("""
<div class="footer">

    ✦ MOON PHASE PROJECT ✦

    <p>Explore • Discover • Understand</p>

    Made with curiosity and passion for astronomy 🌙

</div>
""", unsafe_allow_html=True)

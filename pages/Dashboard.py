import streamlit as st

st.markdown("""
<style>

/* Dashboard Cards */
.metric-card{
    background: rgba(255,255,255,0.45);
    backdrop-filter: blur(15px);
    border-radius: 25px;
    padding: 20px;
    text-align:center;
    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
    border:1px solid rgba(255,255,255,0.5);
}

.metric-title{
    font-size:16px;
    color:#6B5B95;
    font-weight:600;
}

.metric-value{
    font-size:32px;
    color:#574B90;
    font-weight:bold;
}

.welcome-card{
    background: linear-gradient(
    135deg,
    #FFB7D5,
    #C7B3FF,
    #A7D8FF
    );

    border-radius:30px;
    padding:25px;
    color:white;
    text-align:center;
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)

# ==========================
# HEADER
# ==========================

st.markdown("""
<div class="welcome-card">

<h1>🧠 MindCare Dashboard</h1>

<h4>Welcome Back 💜</h4>

<p>Your Mental Health Companion</p>

</div>
""", unsafe_allow_html=True)

# ==========================
# METRICS
# ==========================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">
            🎯 Akurasi Model
        </div>
        <div class="metric-value">
            98.33%
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">
            📊 Jumlah Fitur
        </div>
        <div class="metric-value">
            12
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">
            🤖 Model Digunakan
        </div>
        <div class="metric-value">
            3
        </div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ==========================
# QUOTE
# ==========================

st.markdown("""
<div style="
background:rgba(255,255,255,0.5);
padding:20px;
border-radius:20px;
text-align:center;
">

<h3>🌸 Daily Motivation</h3>

<i>
'Mental health is not a destination,
but a process. It's about how you drive,
not where you're going.'
</i>

</div>
""", unsafe_allow_html=True)
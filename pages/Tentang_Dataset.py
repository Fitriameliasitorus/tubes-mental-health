import streamlit as st

# =========================
# STYLE
# =========================
st.markdown("""
<style>

.info-header{
    background: linear-gradient(
    135deg,
    #FFB7D5,
    #C7B3FF,
    #A7D8FF
    );

    padding:25px;
    border-radius:25px;
    color:white;
    text-align:center;
    margin-bottom:20px;
}

.glass-card{
    background: rgba(255,255,255,0.45);
    backdrop-filter: blur(15px);

    padding:25px;
    border-radius:25px;

    box-shadow:
    0 8px 20px rgba(0,0,0,0.08);

    border:1px solid rgba(255,255,255,0.5);

    margin-bottom:15px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown("""
<div class="info-header">

<h1>📚 Tentang Dataset</h1>

<p>
Dataset yang digunakan untuk analisis
kesehatan mental remaja
</p>

</div>
""", unsafe_allow_html=True)

# =========================
# DATASET INFO
# =========================
st.markdown("""
<div class="glass-card">

<h3>🧠 Nama Dataset</h3>

<p>
Teenager Mental Health and Social Media
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="glass-card">

<h3>📂 Sumber Dataset</h3>

<p>
Kaggle Dataset Repository
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="glass-card">

<h3>🎯 Tujuan Penelitian</h3>

<p>
Dataset ini digunakan untuk menganalisis
hubungan antara penggunaan media sosial
dan kondisi kesehatan mental remaja.

Analisis dilakukan untuk mengetahui
apakah intensitas penggunaan media sosial
berpengaruh terhadap tingkat stres,
kecemasan, depresi, serta kesejahteraan
emosional remaja.
</p>

</div>
""", unsafe_allow_html=True)

# =========================
# MOTIVATION
# =========================
st.markdown("""
<div class="glass-card">

<h3>🌸 Mengapa Dataset Ini Penting?</h3>

<p>
Kesehatan mental remaja menjadi isu yang
semakin penting di era digital.

Melalui dataset ini, diharapkan dapat
diperoleh wawasan mengenai dampak media
sosial terhadap kesehatan mental sehingga
dapat membantu proses deteksi dini dan
pengambilan keputusan yang lebih baik.
</p>

</div>
""", unsafe_allow_html=True)

# =========================
# FACTS
# =========================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📊 Dataset", "1")

with col2:
    st.metric("👥 Target", "Remaja")

with col3:
    st.metric("📱 Topik", "Media Sosial")
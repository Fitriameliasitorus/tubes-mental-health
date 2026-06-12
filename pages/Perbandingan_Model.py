import streamlit as st
import pandas as pd

# ===================== DATA =====================
df = pd.DataFrame({
    "Model": ["Random Forest", "KNN", "SVM"],
    "Akurasi": [96.5, 95.2, 98.33]
})

# ===================== STYLE =====================
st.markdown("""
<style>

.title-card{
    background: linear-gradient(
    135deg,
    #FFB7D5,
    #C7B3FF,
    #A7D8FF
    );

    padding:25px;
    border-radius:25px;
    text-align:center;
    color:white;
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
}

</style>
""", unsafe_allow_html=True)

# ===================== HEADER =====================
st.markdown("""
<div class="title-card">

<h1>📈 Perbandingan Model</h1>

<p>
Performa algoritma yang digunakan
untuk klasifikasi kesehatan mental
</p>

</div>
""", unsafe_allow_html=True)

# ===================== TABEL =====================
st.markdown("""
<div class="glass-card">
<h3>🤖 Hasil Akurasi Model</h3>
</div>
""", unsafe_allow_html=True)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

st.write("")

# ===================== METRIK TERBAIK =====================
best_model = df.loc[df["Akurasi"].idxmax()]

st.success(
    f"🏆 Model Terbaik: {best_model['Model']} "
    f"dengan akurasi {best_model['Akurasi']}%"
)

# ===================== GRAFIK =====================
st.markdown("""
<div class="glass-card">
<h3>📊 Visualisasi Akurasi</h3>
</div>
""", unsafe_allow_html=True)

chart_data = df.set_index("Model")

st.bar_chart(
    chart_data,
    use_container_width=True
)

# ===================== INSIGHT =====================
st.markdown("""
<div class="glass-card">

<h3>💡 Insight</h3>

<ul>
<li>SVM memiliki performa terbaik.</li>
<li>Seluruh model memiliki akurasi di atas 95%.</li>
<li>Model cocok digunakan untuk prediksi kesehatan mental.</li>
</ul>

</div>
""", unsafe_allow_html=True)
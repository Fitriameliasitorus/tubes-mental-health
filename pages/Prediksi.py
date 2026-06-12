import joblib
import numpy as np
import streamlit as st

# =====================
# CEK LOGIN — Redirect ke Login kalau belum login
# =====================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = ""

if not st.session_state.logged_in:
    st.switch_page("app.py")

# =====================
# PAGE CONFIG
# =====================
st.set_page_config(
    page_title="Mental Health Assessment",
    page_icon="🧠",
    layout="wide"
)

# =====================
# LOAD MODEL
# =====================
@st.cache_resource
def load_models():
    model = joblib.load("model_terbaik (3).pkl")
    scaler = joblib.load("scaler (3).pkl")
    label_encoders = joblib.load("label_encoders (3).pkl")
    return model, scaler, label_encoders

try:
    model, scaler, label_encoders = load_models()
except Exception as e:
    st.error(f"❌ Gagal memuat model: {e}")
    st.stop()

# =====================
# STYLE
# =====================

# =====================
# HEADER + USER INFO + LOGOUT
# =====================
col_h1, col_h2 = st.columns([4, 1])

with col_h1:
    st.markdown("""
    <div class="header-card">
    <h1>🧠 Mental Health Assessment</h1>
    <p>
    Analisis Dampak Media Sosial terhadap
    Kesehatan Mental Remaja
    </p>
    </div>
    """, unsafe_allow_html=True)

with col_h2:
    st.write(f"👤 {st.session_state.current_user}")
    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.current_user = ""
        st.switch_page("app.py")

# =====================
# INPUT
# =====================
col1, col2 = st.columns(2)

with col1:

    st.subheader("📱 Kebiasaan Digital")

    age = st.number_input("Usia", 13, 19, 16)

    daily_hours = st.slider(
        "Penggunaan Media Sosial per Hari (jam)",
        0.0, 12.0, 4.0
    )

    platform = st.selectbox(
        "Platform Utama",
        list(label_encoders["platform_usage"].classes_)
    )

    screen_before = st.slider(
        "Screen Time Sebelum Tidur (jam)",
        0.0, 5.0, 1.0
    )

    sleep_hours = st.slider(
        "Jam Tidur per Malam",
        4.0, 10.0, 7.0
    )

    academic = st.slider(
        "Nilai Akademik",
        2.0, 4.0, 3.0
    )

with col2:

    st.subheader("🧠 Kondisi")

    gender = st.selectbox(
        "Jenis Kelamin",
        list(label_encoders["gender"].classes_)
    )

    physical_act = st.slider(
        "Aktivitas Fisik per Hari (jam)",
        0.0, 5.0, 1.0
    )

    social_interaction = st.selectbox(
        "Interaksi Sosial",
        list(label_encoders["social_interaction_level"].classes_)
    )

    stress_level = st.slider("Tingkat Stres", 1, 10, 5)

    anxiety_level = st.slider("Tingkat Kecemasan", 1, 10, 5)

    addiction_level = st.slider("Tingkat Kecanduan", 1, 10, 5)

st.markdown("---")

# =====================
# PREDIKSI
# =====================
if st.button(
    "🧠 Analisis Kesehatan Mental",
    use_container_width=True,
    key="btn_analisis"
):

    try:

        gender_enc = label_encoders["gender"].transform([gender])[0]

        platform_enc = label_encoders["platform_usage"].transform([platform])[0]

        social_enc = label_encoders["social_interaction_level"].transform([social_interaction])[0]

        input_data = np.array([[
            age,
            gender_enc,
            daily_hours,
            platform_enc,
            sleep_hours,
            screen_before,
            academic,
            physical_act,
            social_enc,
            stress_level,
            anxiety_level,
            addiction_level
        ]])

        input_scaled = scaler.transform(input_data)

        prediction = model.predict(input_scaled)[0]

        st.markdown("## 📊 Hasil Analisis")

        col_a, col_b = st.columns([2, 1])

        with col_a:

            if prediction == 1:

                st.markdown("""
                <div class="result-risk">
                <h3>⚠️ Berisiko Gangguan Kesehatan Mental</h3>
                <p>
                Terdapat indikasi risiko terhadap kesehatan mental.
                </p>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("""
                ### 💡 Rekomendasi

                - Kurangi penggunaan media sosial
                - Perbaiki kualitas tidur
                - Tingkatkan aktivitas fisik
                - Perbanyak interaksi sosial
                - Konsultasi dengan psikolog
                """)

            else:

                st.markdown("""
                <div class="result-good">
                <h3>💚 Kesehatan Mental Baik</h3>
                <p>
                Kondisi kesehatan mental berada dalam kategori baik.
                </p>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("""
                ### 💡 Tips Mempertahankan

                - Pertahankan pola tidur yang cukup
                - Tetap aktif secara fisik
                - Batasi penggunaan media sosial
                - Kelola stres dengan baik
                """)

        with col_b:

            if hasattr(model, "predict_proba"):

                proba = model.predict_proba(input_scaled)[0]

                confidence = np.max(proba) * 100

                st.metric("🎯 Confidence", f"{confidence:.1f}%")

                st.write(f"💚 Tidak Berisiko: {proba[0]*100:.1f}%")
                st.progress(float(proba[0]))

                st.write(f"❤️ Berisiko: {proba[1]*100:.1f}%")
                st.progress(float(proba[1]))

                st.caption(f"Prediction = {prediction}")

    except Exception as e:

        st.error(f"❌ Terjadi kesalahan: {e}")

# =====================
# FOOTER
# =====================
st.markdown("---")
st.markdown(
    """
    <p style='text-align:center;
              color:#64748b;
              font-size:14px;'>
    Tubes Besar SI4805 • Analisis Dampak Media Sosial terhadap Kesehatan Mental Remaja
    </p>
    """,
    unsafe_allow_html=True
)
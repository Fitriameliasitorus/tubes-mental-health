import streamlit as st

st.markdown("""
<style>

.logout-card{
    background: rgba(255,255,255,0.55);
    backdrop-filter: blur(15px);

    padding:40px;
    border-radius:30px;

    text-align:center;

    box-shadow:
    0 8px 25px rgba(0,0,0,0.08);
}

.big-icon{
    font-size:80px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="logout-card">

<div class="big-icon">
🌸
</div>

<h2>Keluar dari MindCare?</h2>

<p>
Perjalanan menjaga kesehatan mental adalah langkah yang luar biasa.
Apakah Anda yakin ingin logout?
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

col1, col2, col3 = st.columns([1,2,1])

with col2:

    if st.button("💜 Ya, Logout"):
        st.session_state.logged_in = False
        st.session_state.current_user = ""

        st.success(
            "Sampai jumpa lagi 🌿"
        )

    st.button("🌸 Tetap di MindCare")
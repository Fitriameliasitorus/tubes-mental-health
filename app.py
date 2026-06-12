import streamlit as st

# =========================
# CONFIG
# =========================
st.set_page_config(
    page_title="MindCare",
    page_icon="🧠",
    layout="centered"
)

# =========================
# SESSION STATE
# =========================
if "users" not in st.session_state:
    st.session_state.users = {
        "admin": "123"
    }

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = ""

# Kalau sudah login, langsung ke halaman Prediksi
if st.session_state.logged_in:
    st.switch_page("pages/Prediksi.py")

# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.stApp{
    background: linear-gradient(
    135deg,
    #E7D8FF,
    #FFDDEB,
    #DDF2FF
    );
}

.login-card{
    background: rgba(255,255,255,0.45);
    backdrop-filter: blur(15px);

    padding:35px;
    border-radius:35px;

    border:1px solid rgba(255,255,255,0.5);

    box-shadow:
    0 8px 32px rgba(31,38,135,0.15);
}

.stButton button{
    width:100%;
    border:none;
    border-radius:20px;
    padding:12px;
    font-size:18px;
    font-weight:bold;

    background: linear-gradient(
    90deg,
    #FF9CCB,
    #9B8CFF
    );

    color:white;
    transition:0.3s;
}

.stButton button:hover{
    transform: scale(1.03);
}

.title{
    text-align:center;
    font-size:40px;
    font-weight:700;
    color:#574B90;
}

.subtitle{
    text-align:center;
    color:#7d7d7d;
    margin-bottom:20px;
}

.small-text{
    text-align:center;
    color:gray;
}

</style>
""", unsafe_allow_html=True)

# =========================
# LOGIN PAGE
# =========================
left, center, right = st.columns([1, 2, 1])

with center:

    st.markdown("""
    <div class="login-card">
    """, unsafe_allow_html=True)

    st.markdown(
        """
        <div style="text-align:center;font-size:90px;">
        🧠
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='title'>MindCare</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='subtitle'>Welcome Back 💜</div>",
        unsafe_allow_html=True
    )

    tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

    # LOGIN
    with tab1:

        username = st.text_input(
            "👤 Username",
            key="login_user"
        )

        password = st.text_input(
            "🔒 Password",
            type="password",
            key="login_pass"
        )

        if st.button("Login 💜"):

            if (
                username in st.session_state.users
                and
                st.session_state.users[username] == password
            ):
                st.session_state.logged_in = True
                st.session_state.current_user = username
                st.switch_page("pages/Prediksi.py")
            else:
                st.error("Username atau Password salah")

    # REGISTER
    with tab2:

        new_user = st.text_input(
            "👤 Username Baru",
            key="register_user"
        )

        new_pass = st.text_input(
            "🔒 Password Baru",
            type="password",
            key="register_pass"
        )

        if st.button("Daftar 💖"):

            if new_user == "" or new_pass == "":
                st.warning("Lengkapi semua data")
            elif new_user in st.session_state.users:
                st.warning("Username sudah digunakan")
            else:
                st.session_state.users[new_user] = new_pass
                st.success("Akun berhasil dibuat 💜")

    st.markdown(
        """
        <br>
        <p class="small-text">
        🌸 A safe place to heal, grow, and smile.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.markdown("</div>", unsafe_allow_html=True)
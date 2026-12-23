import streamlit as st
from app.services import autenticar
from app.ui.styles import DESIGN, exibir_logo


def render_login():
    col1, col2, col3 = st.columns([1, 1.4, 1])

    with col2:
        exibir_logo("logo.png", largura=180, centralizado=True)
        st.markdown(
            f"<p style='text-align:center; color:{DESIGN['cor_texto_suave']}; margin-bottom:20px;'>"
            "Sistema Interno de Gestão e Orçamentos</p>",
            unsafe_allow_html=True,
        )

        with st.form("form_login"):
            email = st.text_input("E-mail", placeholder="admin@mkmoveis.com")
            senha = st.text_input("Senha", type="password")
            entrar = st.form_submit_button("Entrar", use_container_width=True, type="primary")

            if entrar:
                if not email or not senha:
                    st.warning("Preencha o e-mail e a senha.")
                    return

                usuario = autenticar(email, senha)
                if usuario:
                    st.session_state["usuario"] = usuario
                    st.rerun()
                else:
                    st.error("E-mail ou senha incorretos.")
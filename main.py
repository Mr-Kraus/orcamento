import streamlit as st
from app.services import listar_clientes, listar_orcamentos, listar_produtos
from app.ui.clientes import render_clientes
from app.ui.inventario import render_inventario
from app.ui.login import render_login
from app.ui.orcamentos import render_orcamentos
from app.ui.styles import aplicar_estilos, cabecalho_pagina, exibir_logo

st.set_page_config(
    page_title="MK Móveis",
    layout="wide",
)

# Aplica o design mestre (Preto e Laranja) em todas as telas
aplicar_estilos()


def render_inicio():
    cabecalho_pagina(
        f"Bem-vindo, {st.session_state['usuario'].nome}",
        "Visão geral da MK Móveis",
        icone_svg="inicio.png",
    )

    clientes = listar_clientes()
    produtos = listar_produtos()
    orcamentos = listar_orcamentos()

    c1, c2, c3 = st.columns(3)
    c1.metric("Clientes Cadastrados", len(clientes))
    c2.metric("Orçamentos Registrados", len(orcamentos))
    c3.metric("Itens no Inventário", len(produtos))

    st.divider()
    st.subheader("Financeiro Geral (Em breve)")
    st.info(
        "Área reservada para controle de custos de produção "
        "(energia, diesel, prestações de máquinas e fluxo de caixa)."
    )


def main():
    if "usuario" not in st.session_state or st.session_state["usuario"] is None:
        render_login()
        return

    with st.sidebar:
        exibir_logo("logo.png", largura=150, centralizado=True)
        st.markdown(
            f"<p style='text-align:center; font-size:0.9rem;'>"
            f"Usuário: <b>{st.session_state['usuario'].nome}</b></p>",
            unsafe_allow_html=True,
        )
        st.divider()

        pagina = st.radio(
            "Navegação",
            ["Início", "Orçamentos", "Clientes", "Inventário"],
            label_visibility="collapsed",
        )

        st.divider()
        if st.button("Sair", use_container_width=True):
            st.session_state["usuario"] = None
            st.rerun()

    if pagina == "Início":
        render_inicio()
    elif pagina == "Orçamentos":
        render_orcamentos()
    elif pagina == "Clientes":
        render_clientes()
    elif pagina == "Inventário":
        render_inventario()


if __name__ == "__main__":
    main()
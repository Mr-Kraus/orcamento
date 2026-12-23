import streamlit as st
from app.models import Cliente, Localizacao
from app.services import cadastrar_cliente, listar_clientes
from app.ui.styles import cabecalho_pagina


def render_clientes():
    cabecalho_pagina(
        "Clientes",
        "Consulte e cadastre os clientes da MK Móveis",
        icone_svg="clientes.png",
    )

    aba_lista, aba_novo = st.tabs(["Consultar Clientes", "Cadastrar Novo"])

    with aba_lista:
        busca = st.text_input("Buscar por nome, CPF ou CNPJ", placeholder="Digite para filtrar...")
        clientes = listar_clientes(busca)

        if not clientes:
            st.info("Nenhum cliente encontrado.")
        else:
            dados = [
                {
                    "ID": c.id,
                    "Nome": c.nome,
                    "Telefone": c.fone or "-",
                    "CPF": c.cpf or "-",
                    "CNPJ": c.cnpj or "-",
                }
                for c in clientes
            ]
            st.dataframe(dados, use_container_width=True, hide_index=True)

    with aba_novo:
        with st.form("form_novo_cliente", clear_on_submit=True):
            st.subheader("Dados Básicos")
            nome = st.text_input("Nome completo *")

            col1, col2, col3 = st.columns(3)
            fone = col1.text_input("Telefone / WhatsApp")
            cpf = col2.text_input("CPF (opcional)")
            cnpj = col3.text_input("CNPJ (opcional)")

            st.subheader("Endereço (opcional)")
            col_end1, col_end2 = st.columns(2)
            cidade = col_end1.text_input("Cidade")
            bairro = col_end2.text_input("Bairro")

            col_end3, col_end4 = st.columns([3, 1])
            descricao = col_end3.text_input("Rua / Referência")
            numero = col_end4.text_input("Número")

            salvar = st.form_submit_button("Salvar Cliente", type="primary")

            if salvar:
                if not nome.strip():
                    st.warning("O nome do cliente é obrigatório.")
                    return

                loc = None
                if cidade.strip():
                    loc = Localizacao(
                        cidade=cidade.strip(),
                        bairro=bairro.strip() or None,
                        descricao=descricao.strip() or None,
                        numero=numero.strip() or None,
                    )

                novo = Cliente(
                    nome=nome.strip(),
                    fone=fone.strip() or None,
                    cpf=cpf.strip() or None,
                    cnpj=cnpj.strip() or None,
                )

                try:
                    cadastrar_cliente(novo, loc)
                    st.success(f"Cliente '{novo.nome}' cadastrado com sucesso!")
                except Exception as e:
                    st.error(f"Erro ao cadastrar (verifique se CPF/CNPJ já existe): {e}")
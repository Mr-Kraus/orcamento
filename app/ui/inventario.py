import streamlit as st
from app.models import Produto
from app.services import atualizar_estoque, cadastrar_produto, listar_produtos
from app.ui.styles import cabecalho_pagina

TIPOS_PRODUTO = ["Placa", "Fita", "Ferragem", "Outro"]


def render_inventario():
    cabecalho_pagina(
        "Inventário",
        "Controle de materiais, quantidades e localização no galpão",
        icone_svg="inventario.png",
    )

    aba_estoque, aba_novo = st.tabs(["Estoque no Galpão", "Cadastrar Material"])

    with aba_estoque:
        col_f1, col_f2 = st.columns([2, 1])
        busca = col_f1.text_input("Buscar produto, cor ou local no galpão")
        filtro_tipo = col_f2.selectbox("Filtrar por tipo", ["Todos"] + TIPOS_PRODUTO)

        tipo_param = "" if filtro_tipo == "Todos" else filtro_tipo
        produtos = listar_produtos(busca=busca, tipo=tipo_param)

        if not produtos:
            st.info("Nenhum material encontrado.")
        else:
            tabela = [
                {
                    "ID": p.id,
                    "Produto": p.nome,
                    "Tipo": p.tipo,
                    "Cor": p.cor or "-",
                    "Qtd": p.quantidade,
                    "Local no Galpão": p.local_galpao or "-",
                    "Preço (R$)": f"{p.preco:.2f}",
                }
                for p in produtos
            ]
            st.dataframe(tabela, use_container_width=True, hide_index=True)

            st.divider()
            st.subheader("Atualização Rápida de Estoque")

            opcoes = {f"{p.nome} ({p.cor or p.tipo}) — Qtd: {p.quantidade}": p for p in produtos}
            escolha = st.selectbox("Selecione o item para atualizar", list(opcoes.keys()))
            prod_sel = opcoes[escolha]

            with st.form("form_atualizar_estoque"):
                c1, c2 = st.columns(2)
                nova_qtd = c1.number_input(
                    "Nova Quantidade",
                    min_value=0.0,
                    value=float(prod_sel.quantidade),
                    step=1.0,
                )
                novo_local = c2.text_input("Local no Galpão", value=prod_sel.local_galpao or "")

                if st.form_submit_button("Atualizar Item", type="primary"):
                    atualizar_estoque(prod_sel.id, nova_qtd, novo_local.strip() or None)
                    st.success("Estoque atualizado!")
                    st.rerun()

    with aba_novo:
        with st.form("form_novo_produto", clear_on_submit=True):
            c1, c2 = st.columns([2, 1])
            nome = c1.text_input("Nome do Produto / Material *")
            tipo = c2.selectbox("Tipo *", TIPOS_PRODUTO)

            c3, c4, c5 = st.columns(3)
            cor = c3.text_input("Cor (para Placas/Fitas)")
            preco = c4.number_input("Preço Unitário (R$)", min_value=0.0, step=1.0)
            quantidade = c5.number_input("Quantidade Inicial", min_value=0.0, step=1.0)

            c6, c7 = st.columns(2)
            local_galpao = c6.text_input("Local no Galpão", placeholder="Ex: Prateleira A2")
            fornecedor = c7.text_input("Fornecedor (opcional)")

            if st.form_submit_button("Salvar Material", type="primary"):
                if not nome.strip():
                    st.warning("Informe o nome do produto.")
                    return

                novo = Produto(
                    nome=nome.strip(),
                    tipo=tipo,
                    preco=preco,
                    quantidade=quantidade,
                    cor=cor.strip() or None,
                    local_galpao=local_galpao.strip() or None,
                    fornecedor=fornecedor.strip() or None,
                )
                cadastrar_produto(novo)
                st.success(f"'{novo.nome}' adicionado ao inventário!")
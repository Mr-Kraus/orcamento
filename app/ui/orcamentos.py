import streamlit as st
from app.models import Cotacao, OrcamentoItem
from app.services import (
    atualizar_status_orcamento,
    buscar_itens_orcamento,
    criar_orcamento,
    listar_clientes,
    listar_orcamentos,
    listar_produtos,
)
from app.ui.styles import cabecalho_pagina

STATUS_OPCOES = ["Rascunho", "Enviado", "Aprovado", "Recusado"]


def render_orcamentos():
    cabecalho_pagina(
        "Orçamentos",
        "Histórico, acompanhamento de status e criação de novos orçamentos",
        icone_svg="orcamentos.png",
    )

    aba_historico, aba_novo = st.tabs(["Histórico de Orçamentos", "Novo Orçamento"])

    # --- ABA 1: HISTÓRICO ---
    with aba_historico:
        orcamentos = listar_orcamentos()

        if not orcamentos:
            st.info("Nenhum orçamento cadastrado ainda.")
        else:
            tabela = [
                {
                    "ID": o["id"],
                    "Data": o["data"],
                    "Cliente": o["cliente"],
                    "Responsável": o["responsavel"],
                    "Status": o["status"],
                    "Total (R$)": f"R$ {o['total_geral']:,.2f}",
                }
                for o in orcamentos
            ]
            st.dataframe(tabela, use_container_width=True, hide_index=True)

            st.divider()
            st.subheader("Detalhes e Status")

            opcoes_orc = {f"#{o['id']} — {o['cliente']} ({o['data']})": o for o in orcamentos}
            sel_label = st.selectbox("Ver detalhes do orçamento", list(opcoes_orc.keys()))
            orc_sel = opcoes_orc[sel_label]

            itens = buscar_itens_orcamento(orc_sel["id"])
            if itens:
                st.table(
                    [
                        {
                            "Produto": i["produto"],
                            "Tipo": i["tipo"],
                            "Cor": i["cor"],
                            "Qtd": i["quantidade"],
                            "Unitário": f"R$ {i['preco_unitario']:.2f}",
                            "Subtotal": f"R$ {i['subtotal']:.2f}",
                        }
                        for i in itens
                    ]
                )

            c_st1, c_st2 = st.columns([2, 1])
            idx_atual = (
                STATUS_OPCOES.index(orc_sel["status"])
                if orc_sel["status"] in STATUS_OPCOES
                else 0
            )
            novo_status = c_st1.selectbox("Alterar status", STATUS_OPCOES, index=idx_atual)

            if c_st2.button("Atualizar Status", use_container_width=True):
                atualizar_status_orcamento(orc_sel["id"], novo_status)
                st.success("Status atualizado!")
                st.rerun()

    # --- ABA 2: NOVO ORÇAMENTO ---
    with aba_novo:
        clientes = listar_clientes()
        produtos = listar_produtos()

        if not clientes:
            st.warning("Cadastre pelo menos um cliente antes de criar um orçamento.")
            return
        if not produtos:
            st.warning("Cadastre pelo menos um produto no inventário antes de criar um orçamento.")
            return

        if "carrinho_orcamento" not in st.session_state:
            st.session_state["carrinho_orcamento"] = []

        mapa_clientes = {f"{c.nome} (ID {c.id})": c.id for c in clientes}
        cliente_label = st.selectbox("Cliente *", list(mapa_clientes.keys()))

        st.subheader("Adicionar Itens")
        mapa_produtos = {f"{p.nome} ({p.cor or p.tipo}) — R$ {p.preco:.2f}": p for p in produtos}

        col_p1, col_p2, col_p3, col_p4 = st.columns([3, 1, 1.2, 1])
        prod_label = col_p1.selectbox("Material", list(mapa_produtos.keys()))
        prod_obj = mapa_produtos[prod_label]

        qtd = col_p2.number_input("Qtd", min_value=0.1, value=1.0, step=1.0)
        preco_unit = col_p3.number_input(
            "Preço (R$)", min_value=0.0, value=float(prod_obj.preco), step=1.0
        )

        if col_p4.button("Adicionar", use_container_width=True):
            st.session_state["carrinho_orcamento"].append(
                {
                    "produto_id": prod_obj.id,
                    "nome": prod_obj.nome,
                    "quantidade": qtd,
                    "preco_unitario": preco_unit,
                    "subtotal": qtd * preco_unit,
                }
            )
            st.rerun()

        carrinho = st.session_state["carrinho_orcamento"]
        if carrinho:
            st.table(
                [
                    {
                        "Material": item["nome"],
                        "Qtd": item["quantidade"],
                        "Unitário": f"R$ {item['preco_unitario']:.2f}",
                        "Subtotal": f"R$ {item['subtotal']:.2f}",
                    }
                    for item in carrinho
                ]
            )
            if st.button("Limpar itens"):
                st.session_state["carrinho_orcamento"] = []
                st.rerun()

        st.divider()
        st.subheader("Custos Extras / Cotação (opcional)")
        col_c1, col_c2, col_c3 = st.columns(3)
        tipo_cot = col_c1.selectbox("Tipo", ["Nenhum", "Mão de Obra", "Frete", "Fornecedor"])
        valor_cot = col_c2.number_input("Valor Extra (R$)", min_value=0.0, value=0.0, step=10.0)
        status_inicial = col_c3.selectbox("Status Inicial", STATUS_OPCOES)

        total_itens = sum(i["subtotal"] for i in carrinho)
        total_final = total_itens + (valor_cot if tipo_cot != "Nenhum" else 0.0)
        st.metric("Valor Total do Orçamento", f"R$ {total_final:,.2f}")

        if st.button("Salvar Orçamento", type="primary", use_container_width=True):
            if not carrinho:
                st.warning("Adicione pelo menos um item ao orçamento.")
                return

            itens_model = [
                OrcamentoItem(
                    produto_id=i["produto_id"],
                    quantidade=i["quantidade"],
                    preco_unitario=i["preco_unitario"],
                )
                for i in carrinho
            ]
            cotacao_model = (
                Cotacao(preco=valor_cot, tipo=tipo_cot)
                if tipo_cot != "Nenhum" and valor_cot > 0
                else None
            )

            usuario_logado = st.session_state["usuario"]
            criar_orcamento(
                cliente_id=mapa_clientes[cliente_label],
                usuario_id=usuario_logado.id,
                itens=itens_model,
                cotacao=cotacao_model,
                status=status_inicial,
            )

            st.session_state["carrinho_orcamento"] = []
            st.success("Orçamento salvo com sucesso no Turso!")
            st.rerun()
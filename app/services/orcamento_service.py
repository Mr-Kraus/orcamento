from datetime import date
from typing import Dict, List, Optional

from app.database import conectar
from app.models import Cotacao, Orcamento, OrcamentoItem


def criar_orcamento(
    cliente_id: int,
    usuario_id: int,
    itens: List[OrcamentoItem],
    cotacao: Optional[Cotacao] = None,
    data_orcamento: Optional[str] = None,
    status: str = "Rascunho",
) -> Orcamento:
    """Salva o orçamento, a cotação (se houver) e todos os itens no Turso."""
    data_str = data_orcamento or date.today().isoformat()

    with conectar() as client:
        cotacao_id = None
        if cotacao is not None:
            rs_cot = client.execute(
                "INSERT INTO cotacoes (preco, tipo) VALUES (?, ?)",
                [cotacao.preco, cotacao.tipo],
            )
            cotacao_id = rs_cot.last_insert_rowid

        rs_orc = client.execute(
            """
            INSERT INTO orcamentos (cliente_id, usuario_id, cotacao_id, data, status)
            VALUES (?, ?, ?, ?, ?)
            """,
            [cliente_id, usuario_id, cotacao_id, data_str, status],
        )
        orcamento_id = rs_orc.last_insert_rowid

        for item in itens:
            rs_item = client.execute(
                """
                INSERT INTO orcamento_itens (orcamento_id, produto_id, quantidade, preco_unitario)
                VALUES (?, ?, ?, ?)
                """,
                [orcamento_id, item.produto_id, item.quantidade, item.preco_unitario],
            )
            item.id = rs_item.last_insert_rowid
            item.orcamento_id = orcamento_id

        return Orcamento(
            id=orcamento_id,
            cliente_id=cliente_id,
            usuario_id=usuario_id,
            cotacao_id=cotacao_id,
            data=data_str,
            status=status,
            itens=itens,
        )


def listar_orcamentos(cliente_id: Optional[int] = None) -> List[Dict]:
    """
    Lista orçamentos com nome do cliente, responsável e valor total calculado.
    Ideal para exibir direto em tabelas na interface.
    """
    sql = """
        SELECT
            o.id,
            o.data,
            o.status,
            c.nome AS cliente_nome,
            u.nome AS usuario_nome,
            COALESCE(SUM(oi.quantidade * oi.preco_unitario), 0) AS total_itens,
            COALESCE(cot.preco, 0) AS valor_cotacao
        FROM orcamentos o
        JOIN clientes c ON c.id = o.cliente_id
        JOIN users u ON u.id = o.usuario_id
        LEFT JOIN orcamento_itens oi ON oi.orcamento_id = o.id
        LEFT JOIN cotacoes cot ON cot.id = o.cotacao_id
    """
    params = []

    if cliente_id is not None:
        sql += " WHERE o.cliente_id = ?"
        params.append(cliente_id)

    sql += " GROUP BY o.id ORDER BY o.data DESC, o.id DESC"

    with conectar() as client:
        rs = client.execute(sql, params)
        return [
            {
                "id": row[0],
                "data": row[1],
                "status": row[2],
                "cliente": row[3],
                "responsavel": row[4],
                "total_itens": float(row[5]),
                "valor_cotacao": float(row[6]),
                "total_geral": float(row[5]) + float(row[6]),
            }
            for row in rs.rows
        ]


def buscar_itens_orcamento(orcamento_id: int) -> List[Dict]:
    """Retorna os produtos detalhados de um orçamento específico."""
    with conectar() as client:
        rs = client.execute(
            """
            SELECT p.nome, p.tipo, p.cor, oi.quantidade, oi.preco_unitario
            FROM orcamento_itens oi
            JOIN produtos p ON p.id = oi.produto_id
            WHERE oi.orcamento_id = ?
            """,
            [orcamento_id],
        )
        return [
            {
                "produto": row[0],
                "tipo": row[1],
                "cor": row[2] or "-",
                "quantidade": float(row[3]),
                "preco_unitario": float(row[4]),
                "subtotal": float(row[3]) * float(row[4]),
            }
            for row in rs.rows
        ]


def atualizar_status_orcamento(orcamento_id: int, novo_status: str) -> None:
    """Atualiza o status do orçamento (ex: 'Rascunho', 'Enviado', 'Aprovado', 'Recusado')."""
    with conectar() as client:
        client.execute(
            "UPDATE orcamentos SET status = ? WHERE id = ?",
            [novo_status, orcamento_id],
        )
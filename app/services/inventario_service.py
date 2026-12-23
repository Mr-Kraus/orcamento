from typing import List, Optional

from app.database import conectar
from app.models import Produto


def cadastrar_produto(produto: Produto) -> Produto:
    """Cadastra um novo produto/material no inventário."""
    with conectar() as client:
        rs = client.execute(
            """
            INSERT INTO produtos (nome, preco, quantidade, fornecedor, tipo, cor, local_galpao)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                produto.nome.strip(),
                produto.preco,
                produto.quantidade,
                produto.fornecedor,
                produto.tipo,
                produto.cor,
                produto.local_galpao,
            ],
        )
        produto.id = rs.last_insert_rowid
        return produto


def listar_produtos(busca: str = "", tipo: str = "") -> List[Produto]:
    """Lista produtos filtrando opcionalmente por nome/cor/local ou tipo."""
    sql = """
        SELECT id, nome, preco, quantidade, fornecedor, tipo, cor, local_galpao
        FROM produtos
        WHERE 1=1
    """
    params = []

    if busca.strip():
        termo = f"%{busca.strip()}%"
        sql += " AND (nome LIKE ? OR cor LIKE ? OR local_galpao LIKE ?)"
        params.extend([termo, termo, termo])

    if tipo.strip():
        sql += " AND tipo = ?"
        params.append(tipo.strip())

    sql += " ORDER BY nome ASC"

    with conectar() as client:
        rs = client.execute(sql, params)
        return [
            Produto(
                id=row[0],
                nome=row[1],
                preco=row[2],
                quantidade=row[3],
                fornecedor=row[4],
                tipo=row[5],
                cor=row[6],
                local_galpao=row[7],
            )
            for row in rs.rows
        ]


def atualizar_estoque(
    produto_id: int,
    nova_quantidade: float,
    local_galpao: Optional[str] = None,
) -> None:
    """Atualiza a quantidade e, se informado, o local do produto no galpão."""
    with conectar() as client:
        if local_galpao is not None:
            client.execute(
                """
                UPDATE produtos
                SET quantidade = ?, local_galpao = ?
                WHERE id = ?
                """,
                [nova_quantidade, local_galpao, produto_id],
            )
        else:
            client.execute(
                """
                UPDATE produtos
                SET quantidade = ?
                WHERE id = ?
                """,
                [nova_quantidade, produto_id],
            )
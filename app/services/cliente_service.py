from typing import List, Optional

from app.database import conectar
from app.models import Cliente, Localizacao


def cadastrar_cliente(
    cliente: Cliente, localizacao: Optional[Localizacao] = None
) -> Cliente:
    """Cadastra a localização (se informada) e o cliente no Turso."""
    with conectar() as client:
        localizacao_id = cliente.localizacao_id

        if localizacao is not None:
            rs_loc = client.execute(
                """
                INSERT INTO localizacoes (cidade, bairro, descricao, numero, mapa)
                VALUES (?, ?, ?, ?, ?)
                """,
                [
                    localizacao.cidade,
                    localizacao.bairro,
                    localizacao.descricao,
                    localizacao.numero,
                    localizacao.mapa,
                ],
            )
            localizacao_id = rs_loc.last_insert_rowid

        rs = client.execute(
            """
            INSERT INTO clientes (nome, cpf, cnpj, fone, localizacao_id)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                cliente.nome.strip(),
                cliente.cpf,
                cliente.cnpj,
                cliente.fone,
                localizacao_id,
            ],
        )

        cliente.id = rs.last_insert_rowid
        cliente.localizacao_id = localizacao_id
        return cliente


def listar_clientes(busca: str = "") -> List[Cliente]:
    """Lista todos os clientes ou filtra por nome, CPF ou CNPJ."""
    with conectar() as client:
        if busca.strip():
            termo = f"%{busca.strip()}%"
            rs = client.execute(
                """
                SELECT id, nome, cpf, cnpj, fone, localizacao_id
                FROM clientes
                WHERE nome LIKE ? OR cpf LIKE ? OR cnpj LIKE ?
                ORDER BY nome ASC
                """,
                [termo, termo, termo],
            )
        else:
            rs = client.execute(
                """
                SELECT id, nome, cpf, cnpj, fone, localizacao_id
                FROM clientes
                ORDER BY nome ASC
                """
            )

        return [
            Cliente(
                id=row[0],
                nome=row[1],
                cpf=row[2],
                cnpj=row[3],
                fone=row[4],
                localizacao_id=row[5],
            )
            for row in rs.rows
        ]


def buscar_cliente_por_id(cliente_id: int) -> Optional[Cliente]:
    """Retorna um único cliente pelo ID."""
    with conectar() as client:
        rs = client.execute(
            """
            SELECT id, nome, cpf, cnpj, fone, localizacao_id
            FROM clientes
            WHERE id = ?
            """,
            [cliente_id],
        )
        if not rs.rows:
            return None

        row = rs.rows[0]
        return Cliente(
            id=row[0],
            nome=row[1],
            cpf=row[2],
            cnpj=row[3],
            fone=row[4],
            localizacao_id=row[5],
        )
from app.database.connection import conectar


TABELAS_SQL = [
    # 1. Usuários (Login)
    """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        whats TEXT,
        senha_hash TEXT NOT NULL
    );
    """,
    # 2. Localizações
    """
    CREATE TABLE IF NOT EXISTS localizacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cidade TEXT NOT NULL,
        bairro TEXT,
        descricao TEXT,
        numero TEXT,
        mapa TEXT
    );
    """,
    # 3. Clientes
    """
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        cpf TEXT UNIQUE,
        cnpj TEXT UNIQUE,
        fone TEXT,
        localizacao_id INTEGER,
        FOREIGN KEY (localizacao_id) REFERENCES localizacoes(id)
    );
    """,
    # 4. Produtos (inclui cor para Placas/Fitas e local_galpao para o inventário)
    """
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        preco REAL NOT NULL DEFAULT 0.0,
        quantidade REAL NOT NULL DEFAULT 0.0,
        fornecedor TEXT,
        tipo TEXT NOT NULL,
        cor TEXT,
        local_galpao TEXT
    );
    """,
    # 5. Cotações
    """
    CREATE TABLE IF NOT EXISTS cotacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        preco REAL NOT NULL,
        tipo TEXT NOT NULL
    );
    """,
    # 6. Orçamentos
    """
    CREATE TABLE IF NOT EXISTS orcamentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id INTEGER NOT NULL,
        usuario_id INTEGER NOT NULL,
        cotacao_id INTEGER,
        data TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'Rascunho',
        FOREIGN KEY (cliente_id) REFERENCES clientes(id),
        FOREIGN KEY (usuario_id) REFERENCES users(id),
        FOREIGN KEY (cotacao_id) REFERENCES cotacoes(id)
    );
    """,
    # 7. Itens do Orçamento (permite múltiplos produtos por orçamento)
    """
    CREATE TABLE IF NOT EXISTS orcamento_itens (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        orcamento_id INTEGER NOT NULL,
        produto_id INTEGER NOT NULL,
        quantidade REAL NOT NULL DEFAULT 1.0,
        preco_unitario REAL NOT NULL,
        FOREIGN KEY (orcamento_id) REFERENCES orcamentos(id) ON DELETE CASCADE,
        FOREIGN KEY (produto_id) REFERENCES produtos(id)
    );
    """,
]


def criar_tabelas():
    """Cria todas as tabelas no banco do Turso em um único lote (batch)."""
    with conectar() as client:
        client.batch(TABELAS_SQL)
        print("Tabelas criadas com sucesso no Turso!")


if __name__ == "__main__":
    criar_tabelas()
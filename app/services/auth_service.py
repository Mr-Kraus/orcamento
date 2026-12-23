import hashlib
import hmac
import secrets
from typing import Optional

from app.database import conectar
from app.models import User


def _gerar_hash_senha(senha: str) -> str:
    """Gera um hash seguro com salt aleatório usando a biblioteca padrão do Python."""
    salt = secrets.token_hex(16)
    hash_bytes = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt.encode("utf-8"), 100_000
    )
    return f"{salt}:{hash_bytes.hex()}"


def _verificar_senha(senha: str, senha_hash: str) -> bool:
    """Compara a senha digitada com o hash salvo no banco."""
    try:
        salt, hash_salvo = senha_hash.split(":")
    except ValueError:
        return False

    hash_tentativa = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt.encode("utf-8"), 100_000
    ).hex()
    return hmac.compare_digest(hash_salvo, hash_tentativa)


def cadastrar_usuario(
    nome: str, email: str, senha: str, whats: Optional[str] = None
) -> User:
    """Cadastra um novo usuário no Turso e retorna o objeto User."""
    senha_hash = _gerar_hash_senha(senha)

    with conectar() as client:
        rs = client.execute(
            """
            INSERT INTO users (nome, email, whats, senha_hash)
            VALUES (?, ?, ?, ?)
            """,
            [nome, email.strip().lower(), whats, senha_hash],
        )
        return User(
            id=rs.last_insert_rowid,
            nome=nome,
            email=email.strip().lower(),
            whats=whats,
            senha_hash=senha_hash,
        )


def autenticar(email: str, senha: str) -> Optional[User]:
    """Valida email e senha. Retorna o User se estiver correto, ou None."""
    with conectar() as client:
        rs = client.execute(
            """
            SELECT id, nome, email, whats, senha_hash
            FROM users
            WHERE email = ?
            """,
            [email.strip().lower()],
        )

        if not rs.rows:
            return None

        row = rs.rows[0]
        user = User(
            id=row[0],
            nome=row[1],
            email=row[2],
            whats=row[3],
            senha_hash=row[4],
        )

        if _verificar_senha(senha, user.senha_hash):
            return user
        return None
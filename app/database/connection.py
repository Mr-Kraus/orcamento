import os
from pathlib import Path
import libsql_client
from dotenv import load_dotenv

# Localiza a raiz do projeto (mk_moveis/) e carrega o .env
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

TURSO_URL = os.getenv("TURSO_DATABASE_URL", "")
TURSO_TOKEN = os.getenv("TURSO_AUTH_TOKEN", "")


def conectar():
    """
    Cria e retorna um cliente síncrono conectado ao banco no Turso via HTTPS.
    Pode ser usado com 'with conectar() as client:' para fechar automaticamente.
    """
    if not TURSO_URL or not TURSO_TOKEN:
        raise ValueError(
            "Credenciais do Turso não encontradas. Verifique o arquivo .env."
        )

    # O libsql-client em Python funciona melhor via HTTPS (evita problemas de WebSocket no Windows)
    url_https = TURSO_URL.replace("libsql://", "https://")

    return libsql_client.create_client_sync(
        url=url_https,
        auth_token=TURSO_TOKEN,
    )
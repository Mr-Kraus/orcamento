import os
from pathlib import Path
import libsql_client
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


def _obter_credencial(chave: str) -> str:
    valor = os.getenv(chave, "")
    if not valor:
        try:
            import streamlit as st
            valor = st.secrets.get(chave, "")
        except Exception:
            pass
    return valor


def conectar():
    url = _obter_credencial("TURSO_DATABASE_URL")
    token = _obter_credencial("TURSO_AUTH_TOKEN")

    if not url or not token:
        raise ValueError(
            "Credenciais do Turso não encontradas. Verifique o .env ou o Streamlit Secrets."
        )

    url_https = url.replace("libsql://", "https://")
    return libsql_client.create_client_sync(url=url_https, auth_token=token)
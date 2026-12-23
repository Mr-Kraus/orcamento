from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    nome: str
    email: str
    senha_hash: str
    whats: Optional[str] = None
    id: Optional[int] = None
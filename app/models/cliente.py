from dataclasses import dataclass
from typing import Optional


@dataclass
class Localizacao:
    cidade: str
    bairro: Optional[str] = None
    descricao: Optional[str] = None
    numero: Optional[str] = None
    mapa: Optional[str] = None
    id: Optional[int] = None


@dataclass
class Cliente:
    nome: str
    cpf: Optional[str] = None
    cnpj: Optional[str] = None
    fone: Optional[str] = None
    localizacao_id: Optional[int] = None
    id: Optional[int] = None
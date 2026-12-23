from dataclasses import dataclass
from typing import Optional


@dataclass
class Produto:
    nome: str
    tipo: str  # Ex: 'Placa', 'Fita', 'Ferragem', 'Outro'
    preco: float = 0.0
    quantidade: float = 0.0
    fornecedor: Optional[str] = None
    cor: Optional[str] = None
    local_galpao: Optional[str] = None
    id: Optional[int] = None
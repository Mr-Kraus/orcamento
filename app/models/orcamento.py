from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Cotacao:
    preco: float
    tipo: str  # Ex: 'Fornecedor', 'Mão de Obra', 'Frete'
    id: Optional[int] = None


@dataclass
class OrcamentoItem:
    produto_id: int
    quantidade: float
    preco_unitario: float
    orcamento_id: Optional[int] = None
    id: Optional[int] = None

    @property
    def subtotal(self) -> float:
        return self.quantidade * self.preco_unitario


@dataclass
class Orcamento:
    cliente_id: int
    usuario_id: int
    data: str  # Formato 'YYYY-MM-DD'
    status: str = "Rascunho"
    cotacao_id: Optional[int] = None
    itens: List[OrcamentoItem] = field(default_factory=list)
    id: Optional[int] = None

    @property
    def valor_total(self) -> float:
        return sum(item.subtotal for item in self.itens)
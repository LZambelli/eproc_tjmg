from dataclasses import dataclass
from typing import List, Dict, Optional


@dataclass
class Parte:
    nome: str
    cpf_cnpj: str
    link_detalhes: str


@dataclass
class Processo:
    numero: str
    link_processo: str
    detalhes: Optional[Dict] = None

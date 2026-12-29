from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from decimal import Decimal

class UnidadeCreate(BaseModel):
    nome: str
    endereco: str
    cidade: str
    tipo: Literal["MATRIZ", "FILIAL"]
    estado: str

class UnidadeResponse(UnidadeCreate):
    id: int
    ativa: bool
    model_config = ConfigDict(from_attributes=True)

class ProdutoCreate(BaseModel):
    nome: str
    descricao: str
    tipo: Literal["BEBIDA", "COMIDA"]
    preco: Decimal = Field(gt=0)

class ProdutoResponse(ProdutoCreate):
    id: int
    ativo: bool
    model_config = ConfigDict(from_attributes=True)
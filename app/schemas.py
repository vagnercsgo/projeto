from pydantic import BaseModel, ConfigDict
from typing import Literal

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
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

class EstoqueCreate(BaseModel):
    unidade_id: int
    produto_id: int
    quantidade: int = Field(ge=0)

class EstoqueResponse(EstoqueCreate):
    model_config = ConfigDict(from_attributes=True)

class UsuarioCreate(BaseModel):
    nome_completo: str
    email: str
    senha: str
    tipo: Literal["ADMIN", "OPERADOR", "CLIENTE"]
    consentimento_fidelidade: bool = False

class UsuarioResponse(BaseModel):
    id: int
    nome_completo: str
    email: str
    tipo: Literal["ADMIN", "OPERADOR", "CLIENTE"]
    ativo: bool
    consentimento_fidelidade: bool
    saldo_fidelidade: int
    model_config = ConfigDict(from_attributes=True)

class LoginRequest(BaseModel):
    email: str
    senha: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
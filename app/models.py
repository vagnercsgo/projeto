from .database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, Numeric, DateTime, ForeignKey, CheckConstraint
from decimal import Decimal
from datetime import datetime

class Unidade(Base):
    __tablename__ = "unidades"

    id: Mapped[int] = mapped_column(Integer, nullable=False, primary_key=True)
    tipo: Mapped[str] = mapped_column(String(10), nullable=False)
    ativa: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    nome: Mapped[str] = mapped_column(String(120), nullable=False)
    endereco: Mapped[str] = mapped_column(String(255), nullable=False)
    cidade: Mapped[str] = mapped_column(String(120), nullable=False)
    estado: Mapped[str] = mapped_column(String(2), nullable=False)

class Produto(Base):
    __tablename__ = "produtos"

    id: Mapped[int] = mapped_column(Integer, nullable=False, primary_key=True)
    nome: Mapped[str] = mapped_column(String(120), nullable=False)
    tipo: Mapped[str] = mapped_column(String(10), nullable=False)
    descricao: Mapped[str] = mapped_column(String(255), nullable=False)
    ativo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    preco: Mapped[Decimal] = mapped_column(Numeric(10,2), nullable=False)

class Estoque(Base):
    __tablename__ = "estoques"
    __table_args__ = (
        CheckConstraint("quantidade >= 0", name="ck_estoques_quantidade_nao_negativa"),
    )

    unidade_id: Mapped[int] = mapped_column(ForeignKey("unidades.id"), nullable=False, primary_key=True)
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"), nullable=False, primary_key=True)
    quantidade: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

class Usuario(Base):
    __tablename__ = "usuarios"
    __table_args__ = (
        CheckConstraint("saldo_fidelidade >= 0", name="ck_usuarios_saldo_nao_negativo"),
    )

    id: Mapped[int] = mapped_column(Integer, nullable=False, primary_key=True)
    nome_completo: Mapped[str] = mapped_column(String(120), nullable=False)
    tipo: Mapped[str] = mapped_column(String(10), nullable=False)
    ativo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    senha_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    consentimento_fidelidade: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    saldo_fidelidade: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

class Pedido(Base):
    __tablename__ = "pedidos"
    __table_args__ = (
        CheckConstraint("valor_total > 0", name="ck_pedidos_valor_maior_zero"),
    )

    id: Mapped[int] = mapped_column(Integer, nullable=False, primary_key=True)
    unidade_id: Mapped[int] = mapped_column(ForeignKey("unidades.id"), nullable=False)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    criado_em: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    canal_pedido: Mapped[str] = mapped_column(String(10), nullable=False)
    status: Mapped[str] = mapped_column(String(30), default="AGUARDANDO_PAGAMENTO", nullable=False)
    valor_total: Mapped[Decimal] = mapped_column(Numeric(10,2), nullable=False)
    observacoes: Mapped[str | None] = mapped_column(String(120), nullable=True)

class ItemPedido(Base):
    __tablename__ = "itens_pedido"
    __table_args__ = (
        CheckConstraint("quantidade > 0", name="ck_itens_pedido_quantidade_maior_zero"),
        CheckConstraint("preco_unitario > 0", name="ck_itens_pedido_preco_maior_zero"),
    )

    pedido_id: Mapped[int] = mapped_column(ForeignKey("pedidos.id"), nullable=False, primary_key=True)
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"), nullable=False, primary_key=True)
    quantidade: Mapped[int] = mapped_column(Integer, nullable=False)
    preco_unitario: Mapped[Decimal] = mapped_column(Numeric(10,2), nullable=False)

class Pagamento(Base):
    __tablename__ = "pagamentos"
    __table_args__ = (
        CheckConstraint("valor > 0", name="ck_pagamentos_valor_maior_zero"),
    )

    id: Mapped[int] = mapped_column(Integer, nullable=False, primary_key=True)
    pedido_id: Mapped[int] = mapped_column(ForeignKey("pedidos.id"), nullable=False)
    metodo: Mapped[str] = mapped_column(String(20), nullable=False)
    status: Mapped[str] = mapped_column(String(10), default="PENDENTE", nullable=False)
    valor: Mapped[Decimal] = mapped_column(Numeric(10,2), nullable=False)
    criado_em: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    motivo_recusa: Mapped[str | None] = mapped_column(String(120), nullable=True)

class ProgramaFidelidade(Base):
    __tablename__ = "programa_fidelidade"
    __table_args__ = (
        CheckConstraint("pontos > 0", name="ck_fidelidade_pontos_maior_zero"),
    )

    id: Mapped[int] = mapped_column(Integer, nullable=False, primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    pedido_id: Mapped[int | None] = mapped_column(ForeignKey("pedidos.id"), nullable=True)
    tipo: Mapped[str] = mapped_column(String(8), nullable=False)
    pontos: Mapped[int] = mapped_column(Integer, nullable=False)
    criado_em: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    descricao: Mapped[str | None] = mapped_column(String(120), nullable=True)
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.database import get_db
from app.models import Unidade, Produto, Estoque, Usuario
from app.schemas import UnidadeCreate, UnidadeResponse, ProdutoCreate, ProdutoResponse, EstoqueCreate, EstoqueResponse, UsuarioCreate, UsuarioResponse, LoginRequest, TokenResponse
from app.security import gerar_hash_senha, verificar_senha, criar_token_acesso

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/unidades", response_model=UnidadeResponse, status_code=201)
def criar_unidade(dados: UnidadeCreate, db: Session = Depends(get_db)):
    unidade = Unidade(**dados.model_dump())
    db.add(unidade)
    db.commit()
    db.refresh(unidade)
    return unidade

@app.get("/unidades", response_model=list[UnidadeResponse])
def listar_unidade(db: Session = Depends(get_db)):
    consulta = select(Unidade)
    unidades = db.scalars(consulta).all()
    return unidades

@app.post("/produtos", response_model=ProdutoResponse, status_code=201)
def criar_produto(dados: ProdutoCreate, db: Session = Depends(get_db)):
    produto = Produto(**dados.model_dump())
    db.add(produto)
    db.commit()
    db.refresh(produto)
    return produto

@app.get("/produtos", response_model=list[ProdutoResponse])
def listar_produtos(db: Session = Depends(get_db)):
    consulta = select(Produto)
    produtos = db.scalars(consulta).all()
    return produtos

@app.put("/estoques", response_model=EstoqueResponse)
def definir_estoque(dados: EstoqueCreate, db: Session = Depends(get_db)):
    
    unidade = db.get(Unidade, dados.unidade_id)
    if unidade is None:
        raise HTTPException(status_code=404, detail="Unidade não encontrada")
    
    produto = db.get(Produto, dados.produto_id)
    if produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    estoque = db.get(Estoque, (dados.unidade_id, dados.produto_id))
    if estoque is None:
        estoque = Estoque(**dados.model_dump())
        db.add(estoque)
    else:
        estoque.quantidade = dados.quantidade
    
    db.commit()
    db.refresh(estoque)
    return estoque

@app.get("/estoques", response_model=list[EstoqueResponse])
def listar_estoques(unidade_id: int | None = None, db: Session = Depends(get_db)):
    consulta = select(Estoque)
    if unidade_id is not None:
        consulta = consulta.where(Estoque.unidade_id == unidade_id)
    estoques = db.scalars(consulta).all()
    return estoques

@app.post("/usuarios", response_model=UsuarioResponse, status_code=201)
def criar_usuario(dados: UsuarioCreate, db: Session = Depends(get_db)):
    email_existente = db.scalar(select(Usuario).where(Usuario.email == dados.email))
    if email_existente is not None:
        raise HTTPException(status_code=409, detail="Email já cadastrado")

    usuario = Usuario(
        nome_completo=dados.nome_completo,
        email=dados.email,
        tipo=dados.tipo,
        consentimento_fidelidade=dados.consentimento_fidelidade,
        senha_hash=gerar_hash_senha(dados.senha)
    )

    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario

@app.post("/login", response_model=TokenResponse)
def login(dados: LoginRequest, db: Session = Depends(get_db)):
    usuario = db.scalar(select(Usuario).where(Usuario.email == dados.email))
    if usuario is None or verificar_senha(dados.senha, usuario.senha_hash) is False or usuario.ativo is False:
        raise HTTPException(status_code=401, detail="Email ou senha inválidos")
    
    return {
        "access_token": criar_token_acesso(usuario.id, usuario.tipo)
    }
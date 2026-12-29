from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.database import get_db
from app.models import Unidade, Produto
from app.schemas import UnidadeCreate, UnidadeResponse, ProdutoCreate, ProdutoResponse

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
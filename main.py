from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Unidade
from app.schemas import UnidadeCreate, UnidadeResponse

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
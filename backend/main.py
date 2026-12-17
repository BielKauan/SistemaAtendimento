from typing import Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select

from database import Base, RegistroMensal, SessionLocal, engine

app = FastAPI(title="Indicadores hospitalares")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Cria a tabela ao iniciar, se ela ainda não existir
Base.metadata.create_all(engine)


# Dados que a API aceita receber
class RegistroEntrada(BaseModel):
    mes_referencia: str = Field(pattern=r"^\d{4}-(0[1-9]|1[0-2])$")
    diagnostico: Literal["inicial", "final"] | None = None
    nedocs: float | None = None
    los_com_internacao: float | None = None
    los_sem_internacao: float | None = None
    tempo_porta_medico: float | None = None
    tmp_hospitalar: float | None = None
    tmp_ps: float | None = None
    fator_utilizacao: float | None = None
    fator_utilizacao_ps: float | None = None
    giro_leitos: float | None = None
    tempo_setup_leitos: float | None = None
    kaizens_propostos: int | None = None
    kaizens_concluidos: int | None = None


@app.post("/api/registros")
def inserir_registro(dados: RegistroEntrada):
    with SessionLocal() as sessao:
        registro = sessao.scalar(
            select(RegistroMensal).where(RegistroMensal.mes_referencia == dados.mes_referencia)
        )
        if registro is None:
            registro = RegistroMensal()
            sessao.add(registro)

        for campo, valor in dados.model_dump().items():
            setattr(registro, campo, valor)

        sessao.commit()
    return {"mensagem": "Registro salvo com sucesso"}


@app.get("/api/visao-geral")
def obter_visao_geral():
    with SessionLocal() as sessao:
        linhas = sessao.scalars(
            select(RegistroMensal).order_by(RegistroMensal.mes_referencia)
        ).all()

    colunas = RegistroMensal.__table__.columns.keys()
    registros = [{c: getattr(linha, c) for c in colunas} for linha in linhas]

    return {
        "meses": [r["mes_referencia"] for r in registros],
        "graficos": {
            "los_com_internacao": [r["los_com_internacao"] for r in registros],
            "los_sem_internacao": [r["los_sem_internacao"] for r in registros],
            "nedocs": [r["nedocs"] for r in registros],
        },
        "ultimo_registro": registros[-1] if registros else None,
    }

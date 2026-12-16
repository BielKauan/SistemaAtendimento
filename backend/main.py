import sqlite3
from fastapi import FastAPI     
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Indicadores hospitalares")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],

)
# Cria a tabela vazia no banco de dados ao iniciar
def iniciar_banco():
    conn = sqlite3.connect("indicadores.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS registros_mensais ( id INTEGER PRIMARY KEY AUTOINCREMENT,
    mes_referencia TEXT UNIQUE,
    nedocs REAL,
    los_com_internacao REAL,
    los_sem_internacao REAL,
    tempo_porta_medico REAL,
    giro_leitos REAL,
    tmp_ps REAL,
    fator_utilizacao REAL)""")

    conn.close()

iniciar_banco()

# Modelo de dados que o sistema aceita receber

class RegistroMensal(BaseModel):
    mes_referencia: str
    nedocs: float
    los_com_internacao: float
    los_sem_internacao: float
    tempo_porta_medico: float
    giro_leitos: float
    tmp_ps: float
    fator_utilizacao: float

#Rota para inserir dados 
@app.post("/api/registros")
def inserir_registro(dados: RegistroMensal):
    conn = sqlite3.connect("indicadores.db")
    cursor = conn.cursor()
    cursor.execute("""INSERT OR REPLACE INTO registros_mensais (mes_referencia, nedocs, los_com_internacao, los_sem_internacao, tempo_porta_medico, giro_leitos, tmp_ps, fator_utilizacao) VALUES (?, ?, ?, ?, ?, ?, ?, ?) """, (
        dados.mes_referencia, dados.nedocs, dados.los_com_internacao, dados.los_sem_internacao, dados.tempo_porta_medico, dados.giro_leitos, dados.tmp_ps, dados.fator_utilizacao ))

    conn.commit()
    conn.close()
    return {"mensagem": "Registro salvo com sucesso"}

# Rota que lê do banco (Retorna lista vazia caso não tenha nenhum dado)
@app.get("/api/visao-geral")
def obter_visao_geral():
    conn = sqlite3.connect("indicadores.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM registros_mensais ORDER BY id ASC")
    linhas = cursor.fetchall()
    conn.close()

    return {
        "meses": [linha["mes_referencia"] for linha in linhas],
        "graficos": {
            "los_com_internacao": [linha["los_com_internacao"] for linha in linhas],
            "los_sem_internacao": [linha["los_sem_internacao"] for linha in linhas],
            "nedocs": [linha["nedocs"] for linha in linhas]
        },
        "ultimo_registro": dict(linhas[-1]) if linhas else None
    }

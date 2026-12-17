from sqlalchemy import String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

# Endereço do banco: é aqui que a troca para o Mysql será feita
DATABASE_URL = "sqlite:///indicadores.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)



class Base(DeclarativeBase):
    pass

class RegistroMensal(Base):
    __tablename__ = "registros_mensais"

    id: Mapped[int] = mapped_column(primary_key=True)
    mes_referencia: Mapped[str] = mapped_column(String(7), unique=True)
    diagnostico: Mapped[str | None] = mapped_column(String(10)) # "ínicio" ou "fim"

    # Pronto socorro
    nedocs: Mapped[float | None]
    los_com_internacao: Mapped[float | None] 
    los_sem_internacao: Mapped[float | None]
    tempo_porta_medico: Mapped[float | None]
    giro_leitos: Mapped[float | None]
    tmp_ps: Mapped[float | None]
    fator_utilizacao: Mapped[float | None]

    #Unidades de Internação
    los_internacao: Mapped[float | None]    
    tmp_ps: Mapped[float | None]
    fator_utilzacao: Mapped[float | None]
    fator_otilizacao_ps: Mapped[float | None]
    giro_leitos_internacao: Mapped[float | None]

    # Kaizens
    kaizens_propostos: Mapped[float | None]
    kaizens_concluidos: Mapped[float | None]
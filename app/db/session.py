# Conteúdo de app/db/session.py (versão de produção)

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
import os

# --- Lógica para conexão segura com Cloud SQL ---
def get_db_engine():
    # Verifica se a variável de ambiente para produção está configurada
    # Esta variável (INSTANCE_CONNECTION_NAME) será configurada no Cloud Run
    if os.environ.get("INSTANCE_CONNECTION_NAME"):
        from google.cloud.sql.connector import Connector

        # Extrai as informações da DATABASE_URL
        # Ex: postgresql://postgres:senha@/postgres
        db_user = settings.DATABASE_URL.split("://")[1].split(":")[0]
        db_pass = settings.DATABASE_URL.split(":")[2].split("@")[0]
        db_name = settings.DATABASE_URL.split("/")[-1]
        
        # Nome da conexão da instância (Ex: projeto:regiao:instancia)
        instance_connection_name = os.environ["INSTANCE_CONNECTION_NAME"]

        connector = Connector()
        
        def getconn():
            conn = connector.connect(
                instance_connection_name,
                "pg8000",
                user=db_user,
                password=db_pass,
                db=db_name
            )
            return conn

        return create_engine("postgresql+pg8000://", creator=getconn)
    
    # Se não estiver em produção, usa a DATABASE_URL padrão do .env
    return create_engine(settings.DATABASE_URL)

engine = get_db_engine()
# --- Fim da lógica ---

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
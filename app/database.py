import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker


#CARGAMOS LAS CREDENCIALES Y OBTENEMOS EL VALOR DE LA VARIABLE
load_dotenv()
#DATABASE_URL CONTIENE LA URL PARA PODER ACCEDER A LA BASE DE DATOS
DATABASE_URL = os.getenv("DATABASE_URL")


#CREAMOS EL ENGINE PARA ADMINISTRAR LA BASE DE DATOS
engine = create_engine(DATABASE_URL) #ENGINE ES EL COMPONENTE QUE ADMINISTRA LAS CONEXIONES

SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
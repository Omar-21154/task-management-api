import os

from dotenv import load_dotenv
from sqlmodel import Session, SQLModel, create_engine

# .env faylındakı dəyişənləri environment variables kimi yükləyirik.
load_dotenv()

# Connection string formatı: postgresql://istifadəçi:şifrə@host:port/baza_adı
# Şifrəni koda yazmırıq, .env faylından oxuyuruq.
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session

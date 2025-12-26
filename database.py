

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c1d9fb11c517468b88bba1546e76417f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3MzY1ODEsInAiOnsicm9hIjp7Im5zIjpbImQ4ZDY1ZjQzLWFhYmItNGE0ZC1iOGY5LWYzMDYzZjI0OTQ2NiJdfSwicnciOnsibnMiOlsiZDhkNjVmNDMtYWFiYi00YTRkLWI4ZjktZjMwNjNmMjQ5NDY2Il19fSwicmlkIjoiMmQ5NjYwNWQtYjViNi00YWVlLTkzYjgtMzgyMDJiNDJlMThlIn0.a1vwY2ZhrcQMvtHYMRDjz6wvoT_pdJS5aGEM6FpuJ2D7SFhPVNB5lP4TttvgxUSaLVbAlO9MPCPb3DpK4Ys0Ag",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


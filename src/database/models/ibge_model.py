from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class IBGEEstados(Base):
    __tablename__ = 'ibge_estados'
    
    id = Column(Integer, primary_key=True)
    ibge_id = Column(Integer, unique=True)
    nome = Column(Text)
    sigla = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class IBGEMunicipios(Base):
    __tablename__ = 'ibge_municipios'
    
    id = Column(Integer, primary_key=True)
    ibge_id = Column(Integer, unique=True)
    nome = Column(Text)
    estado_id = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class IBGENoticias(Base):
    __tablename__ = 'ibge_noticias'
    
    id = Column(Integer, primary_key=True)
    titulo = Column(Text)
    introducao = Column(Text)
    data_publicacao = Column(DateTime)
    url = Column(Text, unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

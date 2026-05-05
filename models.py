from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base

class Auto(Base):
    __tablename__ = "autos"

    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String, index=True)
    modelo = Column(String, nullable=True)
    matricula = Column(String, unique=True, index=True)
    kilometraje = Column(Float)
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from models import Auto
from database import engine
from database import Base
from dependencies import get_db
from pydantic import BaseModel

app = FastAPI()

class AutoCreate(BaseModel):
    marca: str
    modelo: str 
    matricula: str
    kilometraje: float

class AutoResponse(AutoCreate):
    id: int

    class Config:
        orm_mode = True

@app.post("/autos/", response_model=AutoResponse, status_code=201)
async def create_auto(auto: AutoCreate, db: AsyncSession = Depends(get_db)):
    db_auto = Auto(**auto.dict())
    db.add(db_auto)
    await db.commit()
    await db.refresh(db_auto)
    return db_auto

@app.put("/autos/{auto_id}", response_model=AutoResponse)
async def update_auto(auto_id: int, auto: AutoCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Auto).where(Auto.id == auto_id))
    db_auto = result.scalar_one_or_none()
    if not db_auto:
        raise HTTPException(status_code=404, detail="El auto no se encontró")
    for key, value in auto.dict().items():
        setattr(db_auto, key, value)
    await db.commit()
    await db.refresh(db_auto)
    return db_auto

@app.get("/autos/{auto_id}", response_model=AutoResponse)
async def read_auto(auto_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Auto).where(Auto.id == auto_id))
    db_auto = result.scalar_one_or_none()
    if not db_auto:
        raise HTTPException(status_code=404, detail="El auto no se encontró")
    return db_auto

@app.get("/autos/", response_model=list[AutoResponse])
async def list_autos(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Auto))
    return result.scalars().all()


@app.delete("/autos/{auto_id}")
async def delete_auto(auto_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Auto).where(Auto.id == auto_id))
    db_auto = result.scalar_one_or_none()
    if not db_auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    await db.delete(db_auto)
    await db.commit()
    return {"mensaje": "Auto eliminado"}
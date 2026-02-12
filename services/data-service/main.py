from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine
import models
import schemas

models.Base.metadata.create_all(bind = engine)

app = FastAPI(title = 'Data Service - Predictive Maintenance')


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get('/health')
def health():
    return {'status': 'ok'}


@app.post('/records', response_model = schemas.PredictionOut)
def create_record(payload: schemas.PredictionCreate, db: Session = Depends(get_db)):
    record = models.PredictionRecord(**payload.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@app.get('/records', response_model = list[schemas.PredictionOut])
def list_records(limit: int = 50, db: Session = Depends(get_db)):
    return db.query(models.PredictionRecord).order_by(models.PredictionRecord.id.desc()).limit(limit).all()
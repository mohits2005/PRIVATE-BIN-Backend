from fastapi import FastAPI, Depends, HTTPException, Body
from sqlalchemy.orm import Session

from db import SessionLocal
from models import Paste
from schemas import PasteCreate, PasteResponse, PasteAccess
from datetime import datetime, timedelta, timezone

from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/paste", response_model=PasteResponse)
def create_post(paste: PasteCreate, db: Session = Depends(get_db)):

    expires_at=None
    if paste.expires_in:
        expires_at = datetime.utcnow() + timedelta(seconds=paste.expires_in)

    password_hash=None
    if paste.password:
        password_hash=pwd_context.hash(paste.password)


    new_paste=Paste(content=paste.content, expires_at= expires_at, is_one_time=paste.one_time, password_hash=password_hash)
    db.add(new_paste)
    db.commit()
    db.refresh(new_paste)
    return new_paste


@app.get("/paste/{paste_id}")
def get_paste(paste_id: int, db: Session = Depends(get_db)):
    paste = db.query(Paste).filter(Paste.id == paste_id).first()

    if not paste:
        raise HTTPException(status_code=404, detail="Paste not found")
    if paste.expires_at and paste.expires_at < datetime.utcnow():
        raise HTTPException(status_code=410, detail="Paste Expired")
    if paste.is_one_time and paste.is_accessed:
        raise HTTPException(status_code=410, detail="Paste already accessed")

    if paste.is_one_time:
        paste.is_accessed = True
        db.commit()

        
    return paste


@app.post("/paste/{paste_id}/access", response_model=PasteResponse)
def access_paste(paste_id: int, data: PasteAccess, db: Session = Depends(get_db)):

    paste = db.query(Paste).filter(Paste.id==paste_id).first()


    if not paste:
        raise HTTPException(status_code=404, detail="Paste not found")
    
    if paste.expires_at and paste.expires_at < datetime.utcnow():
        raise HTTPException(status_code=410, detail="Paste Expired")
    
    if paste.password_hash:
        if not data.password:
            raise HTTPException(status_code=401, detail="Password Required")
        
        if not pwd_context.verify(data.password, paste.password_hash):
            raise HTTPException(status_code=401, detail="invalid Password")
        
    if paste.is_one_time and paste.is_accessed:
        raise HTTPException(status_code=410, detail="Paste already Accessed")
    
    if paste.is_one_time:
        paste.is_accessed = True
        db.commit() 

    return paste


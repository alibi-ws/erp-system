from fastapi import APIRouter, Request, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from schemas.user_schema import Token
from db.db import get_db
from db.crud.main_ops import login_op


router = APIRouter()


@router.get("/")
def hello():
    return 'Hello World!'


@router.post('/login', response_model=Token)
# @limiter.limit(f"{settings.request_rate_limit}/minute")
# def login(user: LoginSchema, db: Session = Depends(get_db)):
def login(request: Request, login_data: OAuth2PasswordRequestForm  = Depends(), db: Session = Depends(get_db)):
    token = login_op(login_data, db)
    
    return token

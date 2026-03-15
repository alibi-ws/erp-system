from fastapi import APIRouter, HTTPException, Request, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import ValidationError
from sqlalchemy.orm import Session
from auth.auth import authenticate_user
from schemas.user_schema import Token, LoginSchema
from db.db import get_db


router = APIRouter()


@router.get("/")
def hello():
    return 'Hello World!'


@router.post('/login', response_model=Token)
# @limiter.limit(f"{settings.request_rate_limit}/minute")
def login(user: LoginSchema, db: Session = Depends(get_db)):
# def login(request: Request, user: OAuth2PasswordRequestForm  = Depends(), db: Session = Depends(get_db)):
    try:
        access_token = authenticate_user(db, user)
        return {"access_token": access_token, "token_type": "bearer"}        
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

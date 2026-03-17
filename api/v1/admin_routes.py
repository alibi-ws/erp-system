from fastapi import APIRouter, Request, Depends
from schemas.admin_schemas import CreateUser, GetUser
from db.db import get_db
from sqlalchemy.orm import Session
from db.crud.admin_ops import (
    create_user_op, delete_user_op, deactivate_user_op, reactivate_user_op,
    get_user_op, get__all_users_op
)
from auth.auth import get_current_user
from typing import List


router = APIRouter()


@router.post('/create-user', response_model=CreateUser)
def create_user(user_data: CreateUser, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return create_user_op(user_data, db, current_user)
    

@router.delete('/delete-user')
def delete_user(phone_number: str, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    delete_user_op(phone_number, db, current_user)


@router.put('/deactivate-user')
def deactivate_user(phone_number: str, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    deactivate_user_op(phone_number, db, current_user)


@router.put('/reactivate-user')
def reactivate_user(phone_number: str, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    reactivate_user_op(phone_number, db, current_user)


@router.get('/get-user', response_model=GetUser)
def get_user(phone_number: str, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return get_user_op(phone_number, db, current_user)


@ router.get('/get-all-users', response_model=List[GetUser])
def get_all_users(db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    return get__all_users_op(db, current_user)

from schemas.admin_schemas import CreateUser
from sqlalchemy.orm import Session
from auth.auth import get_password_hash
from models.user import User
from pydantic import ValidationError
from fastapi import HTTPException, status


def get_user_by_phone_number(phone_number: str, db: Session):
    return db.query(User).filter(User.phone_number == phone_number).first()


def create_user_op(user_data: CreateUser, db: Session, current_user: dict):
    try:
        role = current_user['role']
        if role != 'admin':
            raise PermissionError("Admin only!")
        
        if get_user_by_phone_number(user_data.phone_number, db):
            raise ValueError("User already exists")

        if user_data.role == 'admin':
            raise ValueError("Cannot create admin user")

        hashed_password = get_password_hash(user_data.password)

        user_db = User(
            name=user_data.name,
            surname=user_data.surname,
            phone_number=user_data.phone_number,
            hashed_password=hashed_password,
            role=user_data.role,
            department=user_data.department,
            supervisor_phone_number=user_data.supervisor_phone_number,
        )

        db.add(user_db)
        db.commit()
        db.refresh(user_db)

        return CreateUser(
            name=user_db.name,
            surname=user_db.surname,
            phone_number=user_db.phone_number,
            password=user_data.password,
            role=user_db.role,
            department=user_db.department,
            supervisor_phone_number=user_db.supervisor_phone_number
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    

def delete_user_op(phone_number: str, db: Session, current_user: dict):
    try:
        role = current_user['role']
        if role != 'admin':
            raise PermissionError("Admin only!")
        
        user = get_user_by_phone_number(phone_number, db)
        
        if not user:
            raise ValueError("User doesnt exist")
        
        if user.role == 'admin':
            raise ValueError("Cannot delete admin user")
        
        db.delete(user)
        db.commit()
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    

def deactivate_user_op(phone_number: str, db: Session, current_user: dict):
    try:
        role = current_user['role']
        if role != 'admin':
            raise PermissionError("Admin only!")
        
        user = get_user_by_phone_number(phone_number, db)
        
        if not user:
            raise ValueError("User doesnt exist")
        
        if user.role == 'admin':
            raise ValueError("Cannot deactivate admin user")
        
        user.is_active = False

        db.add(user)
        db.commit()
        db.refresh(user)
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    

def reactivate_user_op(phone_number: str, db: Session, current_user: dict):
    try:
        role = current_user['role']
        if role != 'admin':
            raise PermissionError("Admin only!")
        
        user = get_user_by_phone_number(phone_number, db)
        
        if not user:
            raise ValueError("User doesnt exist")
        
        if user.role == 'admin':
            raise ValueError("Cannot reactivate admin user")
        
        user.is_active = True

        db.add(user)
        db.commit()
        db.refresh(user)
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


def get_user_op(phone_number: str, db: Session, current_user: dict):
    try:
        role = current_user['role']
        if role != 'admin':
            raise PermissionError("Admin only!")

        user = get_user_by_phone_number(phone_number, db)
        if not user:
            raise ValueError("User doesn't exist")
        
        if user.role == 'admin':
            raise ValueError("Cannot read admin user")
        
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


def get__all_users_op(db: Session, current_user: dict):
    try:
        role = current_user['role']
        if role != 'admin':
            raise PermissionError("Admin only!")
                
        users = db.query(User).all()
        users = [user for user in users if user.role != 'admin']

        return users
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
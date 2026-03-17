from passlib.context import CryptContext
from sqlalchemy.orm import Session
# # Add the project root directory to Python path
# import sys
# import os
# sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from schemas.user_schema import LoginSchema
from models.user import User
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from config.config import settings
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status, WebSocket, WebSocketDisconnect


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(input_password: str, user_hashed_password: str):
    check = pwd_context.verify(input_password, user_hashed_password)

    return check


def authenticate_user(db: Session, login_data: LoginSchema):
    user = db.query(User).filter(User.phone_number == login_data.username).first()
    if user and verify_password(login_data.password, user.hashed_password):
        access_token = create_access_token(
            data={"sub": user.phone_number, "role": user.role}, expites_delta=timedelta(minutes=settings.access_token_expire_minutes)
        )
        return access_token
    
    raise ValueError("Invalid Phone Number or Password!")


def create_access_token(data: dict, expites_delta: timedelta):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + expites_delta
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, settings.secret_key, settings.algorithm)
        phone_number: str = payload.get('sub')
        role: str = payload.get('role')
        if phone_number is None:
            raise credentials_exception
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except JWTError:
        raise credentials_exception
    
    return {'phone_number': phone_number, 'role': role}


if __name__ == "__main__":
    sample_password = "123"
    hashed = get_password_hash(sample_password)
    print(f"Plain password: {sample_password}")
    print(f"Hashed password: {hashed}")

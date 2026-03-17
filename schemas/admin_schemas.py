from pydantic import BaseModel
from typing import Optional, List
from models.user import Role, Department
from config.config import settings


class CreateUser(BaseModel):
    name: str
    surname: str
    phone_number: str
    password: str = settings.default_user_creation_password
    role: Role = Role.regular_user
    department: List[Department] = [""]
    supervisor_phone_number: Optional[List[str]] = [""]


class GetUser(BaseModel):
    name: str
    surname: str
    phone_number: str
    role: Role
    department: List[Department]
    supervisor_phone_number: Optional[List[str]]
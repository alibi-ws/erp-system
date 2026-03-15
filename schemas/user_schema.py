from pydantic import BaseModel


class LoginSchema(BaseModel):
    phone_number: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str
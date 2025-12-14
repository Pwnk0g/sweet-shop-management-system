from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    token: str

class SweetBase(BaseModel):
    name: str
    category: str
    price: float
    quantity: int

class SweetResponse(SweetBase):
    id: int

    class Config:
        orm_mode = True

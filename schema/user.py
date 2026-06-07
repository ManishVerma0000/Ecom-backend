from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str
    password: str
    phone:str
    address:str
    state:str
    city:str
    pincode:str


class LoginUser(BaseModel):
    email: str
    password: str
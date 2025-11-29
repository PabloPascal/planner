from pydantic import BaseModel, EmailStr
from typing import Optional, List 
from .events import Event

class User(BaseModel):
    email : str
    password : str 
    events : Optional[List[Event]]

    # class Config:
    #     schema_extra = {
    #     "example": {
    #     "email": "zycovandreypetrovich@gmail.com",
    #     "username": "strong!!!",
    #     "events": [],
    #         }
    #     }


class UserSignIn(BaseModel):
    email: EmailStr
    password: str

    # class Config:
    #     schema_extra = {
    #     "example": {
    #     "email": "zycovandreypetrovich@gmail.com",
    #     "password": "strong!!!",
    #     "events": [],
    #     }
    #}
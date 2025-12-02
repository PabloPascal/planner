from pydantic import BaseModel
from typing import List, Optional
from sqlmodel import JSON, SQLModel, Field, Column 


class Event(SQLModel, table=True):
    id : int = Field(default=None, primary_key=True)
    title : str
    description : str 
    image : str 
    tags : List[str] = Field(sa_column=Column(JSON))
    location : str 

    class Config:
        json_schema_extra = {
            "example": {
                "title": "FastAPI BookLaunch",
                "image": "https://linktomyimage.com/image.png",
                "description": "We will be discussing the contents of the FastAPI book in this event.Ensure to come with your own copy to win gifts!",
                "tags": ["python", "fastapi", "book", "launch"],
                "location": "Google Meet"
            }
        }



class EventUpdate(SQLModel):
    title : Optional[str]
    description : Optional[str] 
    image : Optional[str] 
    tags : Optional[List[str]] = Field(sa_column=Column(JSON))
    location : Optional[str] 
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "FastAPI BookLaunch",
                "image": "https://linktomyimage.com/image.png",
                "description": "We will be discussing the contents of the FastAPI book in this event.Ensure to come with your own copy to win gifts!",
                "tags": ["python", "fastapi", "book", "launch"],
                "location": "Google Meet"
            }
        }
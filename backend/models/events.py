from pydantic import BaseModel
from typing import List 


class Event(BaseModel):
    id : int 
    title : str
    description : str 
    image : str 
    tags : List[str]
    location : str 

    #class Config:
        # schema_extra = {
        #     "example": {
        #         "title": "FastAPI Book Launch",
        #         "image": "https:\
        #         //linktomyimage.com/image.png",
        #         "description": "we will discusting about our lecture",
        #         "tags": ["python", "fastapi", "book","launch"],
        #         "location": "Google Meet"
        #     }
        # }

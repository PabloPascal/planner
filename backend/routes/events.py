from typing import List 

from fastapi import APIRouter, Body, HTTPException, status
from models.events import Event


event_router = APIRouter(tags=["Events"])

events = []


@event_router.get("/")
async def getAllEvents() -> List[Event]:
    return events


@event_router.get("/{id}")
async def getEvent(id : int) -> Event:
    for event in events:
        if event.id == id:
            return event
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                        detail="this event doesnt exist") 


@event_router.post("/new")
async def createEvent(event : Event=Body(...)) -> dict:
    for evnt in events:
        if evnt.id == event.id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, 
                                detail="already exist")
    events.append(event)
    return {"message" : "event succesfuly added"}

 
@event_router.delete("/{id}")
async def deleteEvent(id : int) -> dict:
    for i in range(len(events)):
        if events[i].id == id:
            events.pop(i)
            return {"message" : "event deleted succesuly"}
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                        detail="this event doesnt exist")
    
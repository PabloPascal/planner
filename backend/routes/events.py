from typing import List 

from fastapi import APIRouter, Body, HTTPException, Request, status, Depends
from models.events import Event, EventUpdate
from database.connection import getSession
from sqlmodel import SQLModel, select


event_router = APIRouter(tags=["Events"])

events = []


@event_router.get("/", response_model=List[Event])
async def getAllEvents(session = Depends(getSession)) -> List[Event]:
    statement = select(Event)
    events = session.exec(statement).all()
    return events


@event_router.get("/{id}", response_model=Event)
async def getEvent(id : int, session = Depends(getSession)) -> Event:

    event = session.get(Event, id)
    if event:
        return event 

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                        detail="this event doesnt exist") 


@event_router.post("/new")
async def createEvent(event : Event, session = Depends(getSession)) -> dict:

    session.add(event)
    session.commit()
    session.refresh(event)

    return {"message" : "event succesfuly added"}

 
@event_router.delete("/{id}", response_model=Event)
async def deleteEvent(id : int, session = Depends(getSession)) -> dict:
    # for i in range(len(events)):
    #     if events[i].id == id:
    #         events.pop(i)
    #         return {"message" : "event deleted succesuly"}
        
    event = session.get(Event, id) 
    
    if event:
        session.delete(event)
        session.commit()
        return {"message" : "event deleted succesuly"}

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                        detail="this event doesnt exist")
    

@event_router.patch("/{id}", response_model = Event)
async def updateEvent(id : int, new_data : EventUpdate, session = Depends(getSession))->dict:
    event = session.get(Event, id)
    
    if event:
        event_data = new_data.model_dump(exclude_unset=True)
        for key, value in event_data.items():
            setattr(event, key, value)
        session.add(event)
        session.commit()
        session.refresh(event)   
        return event 
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="cannot find this event")


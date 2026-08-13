from pydantic import BaseModel

class BookingCreate(BaseModel):
    parent_id:int
    lsa_id:int
from sqlalchemy import Column, Integer, String, ForeignKey, BOOLEAN
from database import Base
from sqlalchemy.orm import relationship

class Parent(Base):
    __tablename__ = "parents"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)

class LSA_Profile(Base):
      __tablename__ = "lsa_profiles"
      id = Column(Integer, primary_key=True, index=True)
      name = Column(String)
      skills = Column(String)
      available = Column(BOOLEAN, default=True)

class Booking_Request(Base):
     __tablename__ = "booking_request"
     id = Column(Integer, primary_key=True, index=True)
     parent_id = Column(Integer, ForeignKey("parents.id"))
     lsa_id = Column(Integer, ForeignKey("lsa_profiles.id"))
     status = Column(String, default="pending") 

     parent = relationship("Parent")
     lsa = relationship("LSA_Profile") 
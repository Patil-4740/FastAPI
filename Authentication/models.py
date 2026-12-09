import enum
from sqlalchemy import Column, String, Integer, Boolean,Enum
from database import Base

class UserRole(str, enum.Enum):
    ADMIN = "admin"
    USER = "user"
    

class User(Base):
    __tablename__ = 'users'

    id=Column(Integer, primary_key=True, index=True)
    username=Column(String(100),unique=True, nullable=False)
    email=Column(String(50),unique=True, nullable=False)
    password=Column(String(100),nullable=False)
    is_activate = Column(Boolean, default=True)

    #Authorizations.
    role = Column(Enum(UserRole), default=UserRole.USER, nullable=False)

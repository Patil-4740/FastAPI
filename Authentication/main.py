from fastapi import FastAPI
from models import User
from schemas import UserCreate, UserLogin
from database import SessionLocal,Base , engine
from security import hash_password, verify_password, create_access_token


app=FastAPI()

Base.metadata.create_all(bind=engine)

@app.post('/user/')
def register(user_data:UserCreate):
    db=SessionLocal()

    user_name=db.query(User).filter(User.username==user_data.username).first()
    if user_name:
        return {'msg':'user already exists...'}

    user_email=db.query(User).filter(User.email==user_data.email).first()
    if user_email:
        return {'msg':'email already exists...'}

    hashed_password=hash_password(user_data.password)

    new_user=User(
        username=user_data.username,
        email=user_data.email,
        password=hashed_password,
        role=user_data.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        'msg':'User register successfully..',
        'data':new_user
    }


# login api
@app.post('/login/')
def login(user_data:UserLogin):
    db=SessionLocal()

    user_name=db.query(User).filter(User.username==user_data.username).first()
    if user_name is None:
        db.close()
        return {'msg':'Invalid username or password..'}

    is_valid=verify_password(user_data.password,user_name.password)

    if not is_valid:
        db.close()
        return {'msg':'Invalid username of password..'}

    #Generate JWT access token
    access_token = create_access_token(data={"sub":str(user_name.id)})

    return {
        'msg':'User login successfully..',
        'username':user_name.username,
        'email':user_name.email,
        'access_token':access_token,
        'token':'bearer'
    }


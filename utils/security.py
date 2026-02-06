from passlib.context import CryptContext

#for creating jwt token
import os
from dotenv import load_dotenv
from datetime import datetime,timedelta
from jose import jwt



pwd_context = CryptContext(
    schemes= ["bcrypt"],
    deprecated = ["auto"]
)

def hash_password(password:str)->str:
    return pwd_context.hash(password)

def verify_password(plain_password:str,hashed_password:str)->str:
    return pwd_context.verify(plain_password,hashed_password)


#for creating jwt token

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))












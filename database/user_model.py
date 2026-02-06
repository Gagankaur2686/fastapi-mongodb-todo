from pydantic import BaseModel,EmailStr
from datetime import datetime

class User(BaseModel):
    email: EmailStr
    password: str
    is_active: bool =True
    is_created: float = datetime.timestamp(datetime.now())
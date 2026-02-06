from fastapi import APIRouter,HTTPException,status
from config import user_collection 
from database.user_model import User
from database.user_schema import UserCreate,UserResponse
from utils.security import hash_password

#Login
from database.user_schema import UserLogin
from utils.security import verify_password
from utils.jwt_handler import create_access_token

router = APIRouter(prefix="/auth",tags=["Authentication"])

@router.post("/signup",response_model=UserResponse,status_code=status.HTTP_201_CREATED)

# signup endpoint

def signup(user: UserCreate):

    # 1. check if user already exists
    existing_user = user_collection.find_one({"email":user.email})
    if existing_user:
        raise HTTPException(status_code=400,detail="user already exists")
    
    # 2. Hash the password 

    hashed_password =  hash_password(user.password)

    # 3. Create user object
    new_user= User(
        email= user.email,
        password=hashed_password
        )
    # 4. save to database

    resp = user_collection.insert_one(dict(new_user))

    # 5. Return safe reponse
    return{
        "id": str(resp.inserted_id),
        "email": user.email
    }


# Login endpoint

@router.post("/login")
def login(user:UserLogin):

    db_user = user_collection.find_one({"email":user.email})

    if not db_user:
        raise HTTPException(status_code=401, detail=f"Invalid credentials")
    
    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token(
        data = {"user_id" : str(db_user["_id"])}
    )

    return {
        "access_token":token,
        "token_type":"bearer"
    }
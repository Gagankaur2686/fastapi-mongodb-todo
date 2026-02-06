from fastapi import FastAPI,APIRouter,HTTPException
from config import todo_collection 
from database.schemas import all_tasks
from database.models import Todo
from bson.objectid import ObjectId
from datetime import datetime
from auth.route import router as auth_router

app = FastAPI()
router = APIRouter(prefix="/todos",tags=["Todods"])


@router.get("/")
def get_all_todos():
    data = todo_collection.find()
    return all_tasks(data)


@router.post("/")
def create_task(new_task :Todo):
    try:
        print(new_task)
        resp =  todo_collection.insert_one(dict(new_task))
        return {"status_code":200, "id":str(resp.inserted_id)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Some error occured {e}")
    

@router.put("/{task_id}")
def update_task(task_id:str, updated_task:Todo):
    try:
        id= ObjectId(task_id)
        existing_doc = todo_collection.find_one({"_id":id,"is_deleted":False})
        if not existing_doc:
            raise HTTPException(status_code=404, detail= f"Task does not exists")
        updated_task.updated_at = datetime.timestamp(datetime.now())
        resp = todo_collection.update_one({"_id":id},{"$set":dict(updated_task)})
        return {"status_code":200, "message":"Task Updated Successfully"}
            
    except Exception as e:
        raise HTTPException(status_code=500, detail =f"Some error occured {e}")
    



@router.delete("/{task_id}")
def delete_task(task_id:str):
    try:
        id= ObjectId(task_id)
        existing_doc = todo_collection.find_one({"_id":id,"is_deleted":False})
        if not existing_doc:
            raise HTTPException(status_code=404, detail= f"Task does not exists")
        
        resp = todo_collection.update_one({"_id":id},{"$set":{"is_deleted":True}})
        return {"status_code":200, "message":"Task deleted Successfully"}
            
    except Exception as e:
        raise HTTPException(status_code=500, detail =f"Some error occured {e}")


# @router.post("/upload")
# def upload_fi(file: UploadFile = File(...)):
#     return {"filename":file.filename}


    
app.include_router(router)
app.include_router(auth_router)



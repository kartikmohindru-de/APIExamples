from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

user_db = {
    1:{"name":"kk","age":20},
    2:{"name":"gg","age":30},
    3:{"name":"ab","age":50}
}

class User(BaseModel):
    name:str
    age:int

@app.put("/User/UpdateUser/{user_id}") #route parameter necessary for put
def user_update(user_id:int,user:User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        return {"message":"User got updated","user":user_db[user_id]}
    else:
        return {"message":"User Not Found"}
@app.delete("/User/DeleteUser/{user_id}") #route parameter necessary for put
def user_delete(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message":"User got deleted succesfully"}
    else:
        return {"message":"User Not Found"}
    

#http://127.0.0.1:8000/User/UpdateUser/2
#http://127.0.0.1:8000/User/DeleteUser/2
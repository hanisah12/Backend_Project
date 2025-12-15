from fastapi import FastAPI
from db.database import engine, Base
from routers.users import users_routers   

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

app.include_router(users_routers)




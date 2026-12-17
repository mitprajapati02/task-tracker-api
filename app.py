from fastapi import FastAPI
from routers.taskRouter import task_router

app = FastAPI()

app.include_router(task_router)



# this is change 

# this is change for ci.yml
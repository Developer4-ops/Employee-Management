from fastapi import FastAPI
from app.routers.employee import router
from app.routers.users import router_user
from app.config.settings import settings
from app.routers.auth import router_login


#App entry point 
app = FastAPI(title=settings.APP_NAME,version=settings.APP_VERSION)

#we will register the routes here in main.py 
app.include_router(router,prefix="/api/v1")
app.include_router(router_user,prefix="/api/v1")
app.include_router(router_login,prefix="/api/v1")

@app.get("/")
def health():
    return {
        "message": "Employee Management Backend Running"
    }
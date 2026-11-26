from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from app.config.settings import settings


engine = create_engine(settings.DATABASE_URL)#fastapi --engine--psql
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)#Cake factory doesn't creates the session but helpful for creating the db sessions 
Base = declarative_base()#Every ORM model inherits from this Base 
#Database Dependency
def get_db():
    db = SessionLocal()#atual sessison creates here (actual cake)
    try:
        yield db# goes to routes perform CRUD
    finally:#After perfoming CRUD routers(fastapi)again send back to this 
        db.close()#db closes sucessfully 
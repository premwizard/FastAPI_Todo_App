from sqlalchemy import create_engine; #used to create connection for database with python app.
from sqlalchemy.orm import sessionmaker, declarative_base; #sessionmaker is a class used for each session lets you talk to the database.declarative_base.declarative_base
#declarative_baselets you create tables using python code . it is a base class for your ORM models

from dotenv import load_dotenv; # Loads Env Variables from a .env File

import os; # os is a module that lets you interact with the operating system


load_dotenv() # this will load variables from .env file

DATABASE_URL = os.getenv("DATABASE_URL") #Get the DATABASE_URL form Env and Store DATABASE_URL Var

engine = create_engine(DATABASE_URL) #Creates database engine (connection to the DB) and store it in engine var

SessionLocal = sessionmaker(bind=engine, autoflush=False) #this will create session and auto delete is false and then bind to the engine that contains DB URL and then store in SessionLocal var

Base = declarative_base() # this will give base class for creating models

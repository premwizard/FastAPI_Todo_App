from sqlalchemy import null
from sqlalchemy import Column, Integer,String, Boolean #importing Column, Integer, String, Boolean from sqlalchemy module

from database import Base; # importing Base from database module

class Todo(Base): #creates a class with the name todo and extends base
    __tablename__ = 'todos' #it tells the orm that this class is a table and the name of the table is todos.
    id = Column(Integer, primary_key=True, index=True) # it is a unique identifier for each row and it is indexed.
    title = Column(String, nullable=False) #it creates a column with the name title and it is a string and it is indexed.
    description = Column(String) #it creates a column with the name description and it is a string and it is indexed.
    completed = Column(Boolean,default=False ) #it creates a column with the name completed and it is a boolean and it is indexed.


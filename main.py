from schemas import TodoCreate
from fastapi import FastAPI, Depends, HTTPException #Importing fastapi 

from schemas import Todo as TodoSchema, TodoCreate

from sqlalchemy.orm import Session

from database import SessionLocal, Base, engine

from models import Todo 


Base.metadata.create_all(bind = engine) 


app = FastAPI() #this will create a fast api application and stored in app var


# Dependency function to manage database session lifecycle per HTTP request
def get_db():  # Defines a generator function used for dependency injection in endpoints
    db = SessionLocal()  # Creates a new database session instance from SessionLocal
    try:  # Begins try block to safely yield the session to the request handler
        yield db  # Provides/injects the session to the endpoint and pauses until endpoint completes
    finally:  # Ensures the cleanup block always executes after request completion or error
        db.close()  # Closes the database connection to prevent leaks and release DB resources

# POST endpoint section to create a new TODO item

@app.post("/todos", response_model = TodoSchema)  # Registers an HTTP POST route at '/todos' and formats response using TodoSchema
def create(todo: TodoCreate, db: Session = Depends(get_db)):  # Endpoint function taking validated JSON payload (todo) and injected database session (db)
    db_todo = Todo(**todo.dict()) #this will create a new todo object and store it in db_todo var
    db.add(db_todo) #Adds the new todo object to the database session
    db.commit() #Commits the transaction to make the new todo persistent in the database
    db.refresh(db_todo) #Refreshes the database object to load any database-generated data (like the new ID)
    return db_todo #Returns the newly created todo object in the response



# GET  -- All Todos

@app.get("/todos", response_model = list[TodoSchema])  # Registers an HTTP GET route at '/todos' returning a list formatted by TodoSchema
def read_todos(db: Session = Depends(get_db)):  # Defines path operation function to fetch all todos using injected DB session (db)
    return db.query(Todo).all()  # Queries the database for all records in the Todo table and returns them as a list


# GET -- Single Todo 

@app.get("/todos/{todo_id}", response_model = TodoSchema)  # Registers an HTTP GET route at '/todos/{todo_id}' with path param todo_id and response formatted by TodoSchema
def read_todo(todo_id: int, db: Session = Depends(get_db)):  # Defines handler function accepting path parameter todo_id and injected DB session (db)
    todo = db.query(Todo).filter(Todo.id == todo_id).first()  # Queries database for the first matching record where Todo.id equals todo_id
    if not todo:  # Checks if no matching record was found in the database
        raise HTTPException(status_code=404, detail="Todo not found")  # Raises HTTP 404 Exception if the requested todo does not exist
    return todo  # Returns the found Todo object, serialized according to TodoSchema

# PUT endpoint section to update an existing TODO item

@app.put("/todos/{todo_id}", response_model=TodoSchema)  # Registers an HTTP PUT route at '/todos/{todo_id}' with path param todo_id and response formatted by TodoSchema
def update_todo(todo_id: int, updated: TodoCreate, db: Session = Depends(get_db)):  # Defines handler function accepting todo_id, request body (updated), and DB session (db)
    todo = db.query(Todo).filter(Todo.id == todo_id).first()  # Queries database for the existing Todo record matching todo_id
    if not todo:  # Checks if no matching record was found in the database
        raise HTTPException(status_code=404, detail="Todo not found")  # Raises HTTP 404 Exception if the requested todo does not exist
    for key, value in updated.dict().items():  # Loops through each key-value pair of the updated data dictionary
        setattr(todo, key, value)  # Dynamically updates each attribute on the existing database todo object
    db.commit()  # Commits the transaction to save changes permanently in the database
    db.refresh(todo)  # Refreshes the database object to load updated data from database
    return todo  # Returns the updated Todo object, serialized according to TodoSchema



# Delete -- Delete Todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)): # Defines handler function accepting todo_id and injected DB session (db)
    todo = db.query(Todo).filter(Todo.id == todo_id).first() #Queries database for the first matching record where Todo.id equals todo_id
    if not todo: # Checks if no matching record was found in the database
        raise HTTPException(status_code=404, detail="Todo not found") # Raises HTTP 404 Exception if the requested todo does not exist
    db.delete(todo) #Deletes the todo object from the database session
    db.commit() #Commits the transaction to save changes permanently in the database
    return {"message": "Todo deleted successfully"}
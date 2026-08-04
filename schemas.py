# Importing BaseModel from Pydantic:
# BaseModel is used as a base class to define data schemas/models in FastAPI.
# It handles request payload validation, response data structuring, and type parsing.

"""
===============================================================================
WHAT IS PYDANTIC?
-------------------------------------------------------------------------------
Pydantic is a data validation and settings management library for Python.
It uses standard Python type hints to enforce data structures and ensure that data 
sent into or out of an application matches the expected types and constraints.

WHY IS IT USED IN FASTAPI?
-------------------------------------------------------------------------------
1. Automatic Data Validation: Automatically validates incoming request data (JSON) 
   against Python types (int, str, bool, list, dict, etc.).
2. Automatic Documentation: Enables FastAPI to automatically generate interactive 
   OpenAPI (Swagger UI) documentation.
3. Clean Data Conversion: Coerces/parses compatible types automatically 
   (e.g., converting a string `"123"` to an integer `123` if typed as `int`).
4. Meaningful Errors: Returns clear, detailed error messages when data fails validation.

KEY FEATURES OF PYDANTIC:
-------------------------------------------------------------------------------
- Type Annotations: Uses native Python type hints (`int`, `str`, `Optional`, etc.).
- Performance: Core validation logic written in Rust (Pydantic V2), making it extremely fast.
- Custom Validation: Support for custom field validators via `@field_validator`.
- JSON Serialization: Easily converts Python objects/models to and from JSON (`model_dump()`, `model_dump_json()`).
- IDE Support: Full autocomplete and linting support in IDEs (VS Code, PyCharm).
- Environment/Settings Management: `pydantic-settings` manages environment variables cleanly.
===============================================================================
"""

from pydantic import BaseModel

# =============================================================================
# WHAT IS A SCHEMA IN PYDANTIC/FASTAPI?
# -----------------------------------------------------------------------------
# A schema in FastAPI is essentially a blueprint or a data structure defined 
# using Pydantic's BaseModel that specifies:
#   1. Expected fields (e.g., title, description, completed)
#   2. Data types for each field (e.g., str, bool)
#   3. Optional fields and default values
#   4. Relationships between models (e.g., One-to-Many)
#   5. Validation rules (min/max lengths, ranges, enums)
#
# They serve as the contract between the frontend and backend.
# 
# WHY DO WE NEED MULTIPLE SCHEMAS (Base, Create, Update, Response)?
# -----------------------------------------------------------------------------
#
# 1. TodoBase (The Foundation):
#    - Contains fields common to all operations: title, description, completed.
#    - Excludes database-specific fields like `id` and `created_at`.
#    - Serves as the parent class from which other schemas inherit.
#
# 2. TodoCreate (For Creating Data):
#    - Inherits from TodoBase.
#    - Typically required fields only (title and description).
#    - No `id` (database generates it).
#    - No `completed` with default (or default can be specified).
#    - Used for POST requests.
#
# 3. TodoUpdate (For Updating Data):
#    - Inherits from TodoBase.
#    - All fields are optional (using Optional[...] or | None).
#    - Allows partial updates (PATCH requests).
#
# 4. Todo (The Response Model):
#    - Inherits from TodoBase.
#    - Includes all fields from Base PLUS database-generated fields:
#      - id (Integer, primary key)
#      - created_at (DateTime)
#    - Used for GET requests (returning full entity).
#
# BENEFITS:
# - DRY (Don't Repeat Yourself): Reuse fields via inheritance.
# - Type Safety: Ensures data consistency.
# - Clear API Contract: Frontend knows exactly what to send/receive.
# - Flexibility: Supports partial updates without breaking the structure.
# =============================================================================

class TodoBase(BaseModel):
    """Base schema for Todo entity - contains common fields."""

    # Core fields shared across all operations
    title: str
    description: str | None = None 
    completed: bool = False


class TodoCreate(TodoBase):
    pass # it inherit all fields from base and we dont have to redefine them here. 


# Todo Schema: Used when returning/reading a Todo item from the API (Response Model).
# It inherits title, description, and completed from TodoBase, and adds the DB-generated id.
class Todo(TodoBase):
    # Unique identifier automatically assigned by the database upon item creation.
    id: int

    # Config class controls how Pydantic behaves when reading or mapping data.
    class Config:
        # orm_mode = True allows Pydantic to read database models directly (e.g. SQLAlchemy objects),
        # converting object attributes (like todo.id, todo.title) into dictionary/JSON format.
        # Note: In Pydantic V2, `orm_mode = True` is updated to `from_attributes = True`.
        from_attributes = True



# FastAPI Todo REST API with PostgreSQL & SQLAlchemy

A clean, asynchronous-ready **Todo REST API** built with **FastAPI**, **PostgreSQL**, **SQLAlchemy ORM**, and **Pydantic V2**.

---

## 🚀 Features

- **Full CRUD Operations**:
  - **Create** new Todo items (`POST /todos`)
  - **Read** all Todo items (`GET /todos`)
  - **Read** a single Todo item by ID (`GET /todos/{todo_id}`)
  - **Update** an existing Todo item (`PUT /todos/{todo_id}`)
  - **Delete** a Todo item (`DELETE /todos/{todo_id}`)
- **Database Integration**: Managed with SQLAlchemy ORM connected to PostgreSQL.
- **Data Validation**: Strict request/response validation powered by Pydantic V2.
- **Environment Management**: Safe credential storage using `python-dotenv`.
- **Auto-Generated Docs**: Interactive OpenAPI Swagger documentation available at `/docs`.

---

## 🛠️ Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database**: [PostgreSQL](https://www.postgresql.org/)
- **ORM**: [SQLAlchemy 2.0](https://www.sqlalchemy.org/)
- **Data Validation**: [Pydantic V2](https://docs.pydantic.dev/)
- **Driver**: `psycopg2-binary`
- **ASGI Server**: [Uvicorn](https://www.uvicorn.org/)

---

## 📁 Project Structure

```text
FASTAPI/
├── .env                  # Environment variables (Database URL)
├── .gitignore            # Git ignore file
├── database.py           # Database engine, session maker, and Base setup
├── main.py               # FastAPI application & API route handlers
├── models.py             # SQLAlchemy database models
├── schemas.py            # Pydantic data validation schemas
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd FASTAPI
```

### 2. Create and Activate Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables (`.env`)
Create a `.env` file in the project root directory with your PostgreSQL connection URL:

```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/fastapi_todo
```

> **Note**: Replace `postgres`, `your_password`, and `fastapi_todo` with your actual PostgreSQL user, password, and database name.

---

## 🏃 Running the Application

Start the Uvicorn development server:

```bash
uvicorn main:app --reload
```

The server will be available at: **`http://127.0.0.1:8000`**

---

## 📖 Interactive API Documentation

FastAPI automatically generates interactive Swagger documentation:

- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🔌 API Endpoints & `curl` Examples

### 1. Create a Todo (`POST /todos`)

**Command Prompt (`cmd.exe`)**:
```cmd
curl -X POST "http://127.0.0.1:8000/todos" -H "Content-Type: application/json" -d "{\"title\": \"Learn FastAPI\", \"description\": \"Build a Todo App with PostgreSQL\", \"completed\": false}"
```

**Request Body**:
```json
{
  "title": "Learn FastAPI",
  "description": "Build a Todo App with PostgreSQL",
  "completed": false
}
```

---

### 2. Get All Todos (`GET /todos`)

```cmd
curl http://127.0.0.1:8000/todos
```

**Response**:
```json
[
  {
    "id": 1,
    "title": "Learn FastAPI",
    "description": "Build a Todo App with PostgreSQL",
    "completed": false
  }
]
```

---

### 3. Get Todo by ID (`GET /todos/{todo_id}`)

```cmd
curl http://127.0.0.1:8000/todos/1
```

---

### 4. Update Todo (`PUT /todos/{todo_id}`)

```cmd
curl -X PUT "http://127.0.0.1:8000/todos/1" -H "Content-Type: application/json" -d "{\"title\": \"Master FastAPI\", \"description\": \"Completed Todo App\", \"completed\": true}"
```

---

### 5. Delete Todo (`DELETE /todos/{todo_id}`)

```cmd
curl -X DELETE "http://127.0.0.1:8000/todos/1"
```

**Response**:
```json
{
  "message": "Todo deleted successfully"
}
```

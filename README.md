# FastAPI CRUD Application

A simple CRUD application built with FastAPI.

## Setup

1. Clone the repository

```bash
git clone <repository-url>
cd fastapi-crud
```

2. Create and activate the virtual environment

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On Unix or MacOS
source venv/bin/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Run the application

```bash
uvicorn main:app --reload
```

5. Access the API documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

```
fastapi-crud/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── item.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── item.py
│   └── routes/
│       ├── __init__.py
│       └── items.py
│
├── venv/
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

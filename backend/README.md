# Backend for Phase II Full-Stack Todo Application

Backend implementation for Phase II Full-Stack Todo Application featuring JWT-based authentication and secure task management. The system provides RESTful API endpoints for user registration/login and task CRUD operations with strict user-ownership enforcement. Built with FastAPI, async SQLAlchemy, and Neon PostgreSQL following spec-driven development principles.

## Tech Stack

- Python 3.11+
- FastAPI
- SQLAlchemy (Async)
- Alembic
- Better Auth (JWT-based authentication)
- Pydantic v2
- Uvicorn
- asyncpg
- python-dotenv
- passlib[bcrypt]
- python-jose

## Setup Instructions

### Prerequisites

- Python 3.11+
- PostgreSQL (for local development) or NeonDB account (for production)
- pip package manager
- Virtual environment tool (venv recommended)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```
   
   Then update the values in `.env` with your actual configuration.

5. Initialize the database and run migrations:
   ```bash
   # Generate initial migration (first time only)
   alembic revision --autogenerate -m "Initial migration"
   
   # Apply migrations
   alembic upgrade head
   ```

6. Run the application:
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

The API will be available at `http://localhost:8000`.

## API Endpoints

### Authentication
- `POST /auth/signup` - Create new user account
- `POST /auth/login` - Authenticate user and get JWT token
- `POST /auth/logout` - Logout user

### Tasks (JWT required)
- `GET /tasks` - Get all user's tasks
- `POST /tasks` - Create a new task
- `GET /tasks/{id}` - Get a specific task
- `PUT /tasks/{id}` - Update a task
- `DELETE /tasks/{id}` - Delete a task
- `PATCH /tasks/{id}/toggle` - Toggle task completion status

## Project Structure

```
backend/
├── src/
│   ├── main.py                 # Application entry point
│   ├── core/
│   │   ├── config.py          # Configuration settings
│   │   └── security.py        # Security utilities (JWT, hashing)
│   ├── auth/
│   │   ├── routes.py          # Authentication endpoints
│   │   ├── schemas.py         # Pydantic models for auth
│   │   └── service.py         # Authentication business logic
│   ├── tasks/
│   │   ├── routes.py          # Task endpoints
│   │   ├── schemas.py         # Pydantic models for tasks
│   │   └── service.py         # Task business logic
│   ├── db/
│   │   ├── session.py         # Database session management
│   │   ├── models.py          # SQLAlchemy models
│   │   └── base.py            # Base model
│   ├── middleware/
│   └── utils/
├── alembic/
│   ├── versions/              # Migration files
│   └── env.py                 # Alembic environment
├── alembic.ini               # Alembic configuration
├── requirements.txt          # Python dependencies
└── .env.example             # Environment variable template
```

## Development Commands

### Running Tests
```bash
pytest
```

### Generating Migrations
```bash
alembic revision --autogenerate -m "Description of changes"
```

### Applying Migrations
```bash
alembic upgrade head
```

### Running in Production Mode
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## Key Technologies

- **FastAPI**: Modern, fast web framework for building APIs with Python 3.7+
- **SQLAlchemy**: SQL toolkit and Object-Relational Mapping (ORM) library
- **Pydantic**: Data validation and settings management using Python type hints
- **Alembic**: Database migration tool for SQLAlchemy
- **Passlib**: Password hashing library
- **Python-Jose**: JSON Web Token (JWT) implementation

## Security Notes

- All task endpoints require a valid JWT token
- Passwords are hashed using bcrypt
- Input validation is performed using Pydantic models
- SQL injection is prevented through ORM usage
- CORS is configured to allow only the frontend domain
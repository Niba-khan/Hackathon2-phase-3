# Quickstart Guide: Backend for Phase II Full-Stack Todo Application

## Prerequisites

- Python 3.11+
- PostgreSQL (for local development) or NeonDB account (for production)
- pip package manager
- Virtual environment tool (venv recommended)

## Setup Instructions

### 1. Clone and Navigate to Project
```bash
git clone <repository-url>
cd backend
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
Create a `.env` file in the project root with the following variables:

```env
DATABASE_URL=postgresql+asyncpg://username:password@localhost/dbname
NEON_DB_URL=your_neon_db_connection_string
BETTER_AUTH_SECRET=your_jwt_secret_key
BETTER_AUTH_URL=http://localhost:8000
ACCESS_TOKEN_EXPIRE_MINUTES=30
SECRET_KEY=your_secret_key_for_password_hashing
ALGORITHM=HS256
```

### 5. Database Setup
Initialize the database and run migrations:

```bash
# Initialize alembic (first time only)
alembic init alembic

# Generate initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

### 6. Run the Application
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

## Troubleshooting

### Common Issues

1. **Database Connection Errors**: Verify DATABASE_URL in your .env file is correct
2. **JWT Authentication Failures**: Check that BETTER_AUTH_SECRET matches between frontend and backend
3. **Migration Errors**: Ensure your database is accessible and credentials are correct
4. **Dependency Issues**: Make sure you're using Python 3.11+ and have activated your virtual environment

### Getting Help

- Check the API documentation at `http://localhost:8000/docs`
- Review the project's issue tracker
- Contact team members via the designated communication channel
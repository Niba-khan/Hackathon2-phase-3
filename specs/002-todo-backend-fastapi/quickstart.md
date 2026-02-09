# Quickstart Guide: Todo Backend with FastAPI

## Prerequisites

- Python 3.11 or higher
- PostgreSQL database (Neon recommended)
- pip package manager
- Git

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-directory>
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
Create a `.env` file based on `.env.example`:
```bash
cp .env.example .env
```

Edit `.env` with your actual values:
```env
NEON_DB_URL=postgresql://username:password@host:port/database
BETTER_AUTH_SECRET=your-secret-key-here
BETTER_AUTH_URL=http://localhost:3000
```

### 5. Database Setup
Run database migrations:
```bash
alembic upgrade head
```

### 6. Run the Application
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The application will be available at `http://localhost:8000`

## API Endpoints

### Authentication
- `POST /auth/signup` - Create a new user account
- `POST /auth/login` - Authenticate user and return JWT

### Tasks
- `GET /tasks` - Get all tasks for authenticated user
- `POST /tasks` - Create a new task
- `GET /tasks/{id}` - Get a specific task
- `PUT /tasks/{id}` - Update a task
- `DELETE /tasks/{id}` - Delete a task
- `PATCH /tasks/{id}/toggle` - Toggle task completion status

## Development

### Running Tests
```bash
pytest
```

### Running Linting
```bash
ruff check .
```

### Creating Migrations
```bash
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

## Environment Variables

- `NEON_DB_URL`: PostgreSQL connection string for Neon database
- `BETTER_AUTH_SECRET`: Secret key for JWT signing
- `BETTER_AUTH_URL`: Frontend URL for authentication redirect
- `ACCESS_TOKEN_EXPIRE_MINUTES`: JWT expiration time in minutes (default: 10080 for 7 days)

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Verify NEON_DB_URL is correct
   - Check if database is accessible
   - Ensure migrations are applied

2. **JWT Authentication Failing**
   - Confirm BETTER_AUTH_SECRET matches frontend
   - Check token expiration settings

3. **CORS Errors**
   - Verify frontend URL in CORS configuration
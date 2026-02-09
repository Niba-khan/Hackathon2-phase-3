# Data Model: Todo Backend with FastAPI

## Overview
This document defines the data models for the Todo Backend with FastAPI, Neon PostgreSQL, and JWT authentication.

## Entity Definitions

### User Entity
- **Name**: User
- **Fields**:
  - `id`: UUID (primary key, default: generated)
  - `email`: String (unique, required, max_length: 255)
  - `hashed_password`: String (required, max_length: 255)
  - `created_at`: DateTime (default: current timestamp)
- **Relationships**:
  - One-to-Many: User → Tasks (user.tasks)
- **Validation Rules**:
  - Email must be a valid email format
  - Email must be unique across all users
  - Email and password are required for creation
- **Indexes**:
  - Unique index on email field

### Task Entity
- **Name**: Task
- **Fields**:
  - `id`: UUID (primary key, default: generated)
  - `title`: String (required, max_length: 255)
  - `description`: Text (optional, max_length: 1000)
  - `is_completed`: Boolean (default: False)
  - `user_id`: UUID (foreign key → users.id, required)
  - `created_at`: DateTime (default: current timestamp)
  - `updated_at`: DateTime (default: current timestamp, updated on change)
- **Relationships**:
  - Many-to-One: Task → User (task.user)
- **Validation Rules**:
  - Title is required and must be at least 1 character
  - Title must not exceed 255 characters
  - Description is optional and must not exceed 1000 characters
  - user_id must reference an existing user
- **Indexes**:
  - Index on user_id field (for efficient user-specific queries)
  - Index on is_completed field (for filtering completed/incomplete tasks)
  - Composite index on (user_id, is_completed) for efficient combined queries

## State Transitions

### Task State Transitions
- **Initial State**: `is_completed = False`
- **Transition 1**: `is_completed = False` → `is_completed = True` (when task is marked as complete)
- **Transition 2**: `is_completed = True` → `is_completed = False` (when task is marked as incomplete)

## Relationship Constraints

### User-Task Relationship
- Each task must belong to exactly one user
- When a user is deleted, all their tasks should be deleted (CASCADE delete)
- A user can have zero or many tasks
- A task cannot exist without a user

## Data Validation

### User Validation
- Email format validation using regex pattern
- Password strength validation (handled during authentication)
- Uniqueness validation on email field

### Task Validation
- Title length validation (1-255 characters)
- Description length validation (0-1000 characters)
- Foreign key validation for user_id
- Ownership validation (users can only operate on their own tasks)

## API Response Formats

### User Response Format
```json
{
  "id": "uuid-string",
  "email": "user@example.com",
  "created_at": "2023-01-01T00:00:00Z"
}
```

### Task Response Format
```json
{
  "id": "uuid-string",
  "title": "Task title",
  "description": "Task description",
  "is_completed": false,
  "user_id": "uuid-string",
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

### Task Creation Request Format
```json
{
  "title": "Task title",
  "description": "Task description"
}
```

### Task Update Request Format
```json
{
  "title": "Updated task title",
  "description": "Updated task description",
  "is_completed": true
}
```
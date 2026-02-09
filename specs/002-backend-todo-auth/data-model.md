# Data Model: Backend for Phase II Full-Stack Todo Application

## Overview
This document defines the data models for the backend of the Phase II Full-Stack Todo Application, including entity definitions, relationships, and validation rules.

## Entities

### User Entity
**Description**: Represents a registered user in the system

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the user
- `email`: String (Unique, Required) - User's email address for login
- `hashed_password`: String (Required) - BCrypt hashed password
- `created_at`: DateTime (Auto-generated) - Timestamp when user was created
- `updated_at`: DateTime (Auto-generated) - Timestamp when user was last updated

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Email length between 5 and 255 characters
- Password must be at least 8 characters when being hashed

**Relationships**:
- One-to-Many: User → Tasks (one user can have many tasks)

### Task Entity
**Description**: Represents a task belonging to a specific user

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the task
- `title`: String (Required) - Title of the task
- `description`: String (Optional, Nullable) - Detailed description of the task
- `is_completed`: Boolean (Default: False) - Completion status of the task
- `user_id`: UUID (Foreign Key) - Reference to the owning user
- `created_at`: DateTime (Auto-generated) - Timestamp when task was created
- `updated_at`: DateTime (Auto-generated) - Timestamp when task was last updated

**Validation Rules**:
- Title must be between 1 and 255 characters
- Title cannot be empty or whitespace-only
- Description length must be less than 1000 characters if provided
- User_id must reference an existing user
- Only the owner can modify the task

**Relationships**:
- Many-to-One: Task → User (many tasks belong to one user)

## State Transitions

### Task State Transitions
- **Incomplete → Complete**: When user marks task as done via toggle or update endpoint
- **Complete → Incomplete**: When user marks task as undone via toggle or update endpoint

## Constraints

### Business Logic Constraints
- Users can only access and modify their own tasks
- Task ownership cannot be transferred between users
- Deleting a user should cascade delete their tasks (to be configured in the relationship)

### Data Integrity Constraints
- Foreign key constraint on user_id referencing users table
- Unique constraint on email in users table
- Not-null constraints on required fields
- Check constraint to ensure title is not empty

## Indexes

### Recommended Indexes
- Index on `users.email` for efficient login lookups
- Index on `tasks.user_id` for efficient filtering by user
- Composite index on `tasks.user_id` and `tasks.is_completed` for common queries
- Index on `tasks.created_at` for chronological sorting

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

### Task List Response Format
```json
{
  "tasks": [
    {
      "id": "uuid-string",
      "title": "Task title",
      "description": "Task description",
      "is_completed": false,
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-01T00:00:00Z"
    }
  ],
  "total_count": 1
}
```
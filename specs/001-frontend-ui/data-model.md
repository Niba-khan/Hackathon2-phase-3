# Data Model for Frontend UI

## User Entity
**Fields**:
- id: string (unique identifier)
- email: string (user's email address, required)
- name: string (user's display name, optional)
- createdAt: Date (account creation timestamp)
- updatedAt: Date (last update timestamp)

**Validation rules**:
- Email must be a valid email format
- Email must be unique
- Name must not exceed 100 characters if provided

## Task Entity
**Fields**:
- id: string (unique identifier)
- title: string (task title, required)
- description: string (task description, optional)
- completed: boolean (completion status, default: false)
- userId: string (foreign key to User, required)
- createdAt: Date (task creation timestamp)
- updatedAt: Date (last update timestamp)
- dueDate: Date (optional due date)

**Validation rules**:
- Title must be between 1 and 200 characters
- Description must not exceed 1000 characters if provided
- UserId must reference an existing user
- Due date must not be in the past (client-side validation)

## State Transitions

### Task State Transitions
- Pending → Completed: When user toggles completion status
- Completed → Pending: When user toggles completion status
- Draft → Saved: When user creates a new task
- Saved → Deleted: When user deletes a task

### Authentication State Transitions
- Anonymous → Authenticated: When user successfully logs in
- Authenticated → Anonymous: When user logs out
- Authenticated → Expired: When JWT token expires
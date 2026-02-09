# Feature Specification: Backend for Phase II Full-Stack Todo Application

**Feature Branch**: `002-backend-todo-auth`
**Created**: Saturday, February 7, 2026
**Status**: Draft
**Input**: User description: "Backend for Phase II Full-Stack Todo Application Context: - Frontend is already implemented using Next.js (App Router), TypeScript, Tailwind CSS - Frontend uses JWT-based authentication and expects REST APIs - sp.constitution.md is finalized and MUST be followed strictly - Backend must integrate seamlessly with existing frontend - Project is for a hackathon and must be production-quality Target Audience: - Developers evaluating backend architecture - Judges reviewing scalability, security, and integration quality - Frontend consuming secure APIs Tech Stack: - Python 3.11+ - FastAPI - PostgreSQL (Neon) - SQLAlchemy (Async) - Alembic for migrations - Better Auth (JWT-based authentication) - Pydantic v2 - Uvicorn Environment Variables (must be used via .env): - neon-db-url - BETTER_AUTH_SECRET - BETTER_AUTH_URL Backend Responsibilities: - User authentication & authorization - Task CRUD operations - Secure JWT-based API access - Database persistence - Frontend-ready API responses Authentication Requirements: 1. Implement Better Auth with JWT 2. Signup endpoint 3. Signin endpoint 4. Token validation middleware 5. Protect all task-related routes 6. Extract user identity from JWT 7. Reject unauthorized requests with proper HTTP errors Database Requirements: - Use PostgreSQL (Neon) - Use async SQLAlchemy engine - Tables: - users - id (UUID / primary key) - email (unique) - hashed_password - created_at - tasks - id (UUID / primary key) - title - description (nullable) - is_completed (boolean) - user_id (foreign key) - created_at - updated_at - One-to-many relationship: User → Tasks API Endpoints: Authentication: - POST /auth/signup - POST /auth/login - POST /auth/logout (token-based) Tasks (Protected): - GET /tasks → list user tasks - POST /tasks → create task - GET /tasks/{id} → get single task - PUT /tasks/{id} → update task - DELETE /tasks/{id} → delete task - PATCH /tasks/{id}/toggle → toggle completion API Behavior Rules: - All task routes must require valid JWT - Users can ONLY access their own tasks - Validate all inputs using Pydantic schemas - Return consistent JSON responses - Use proper HTTP status codes Project Structure Requirements: - src/ - main.py - core/ - config.py - security.py - auth/ - routes.py - schemas.py - service.py - tasks/ - routes.py - schemas.py - service.py - db/ - session.py - models.py - base.py - middleware/ - utils/ Integration Requirements: - API response shape must match frontend expectations - JWT token format compatible with frontend auth logic - CORS configured for frontend (localhost:3000) - Backend must run independently and connect to frontend without changes Security Requirements: - Password hashing (bcrypt or equivalent) - No plain-text passwords - JWT expiration handling - SQL injection protection via ORM - Proper error handling (no sensitive data leaks) Non-Functional Requirements: - Clean, readable, maintainable code - Async-first architecture - Separation of concerns (routes, services, schemas) - Ready for deployment Out of Scope: - Frontend UI - AI or chatbot features - Admin dashboards - Email services Success Criteria: - Backend runs without errors - Frontend authenticates users successfully - Tasks are created, fetched, updated, and deleted correctly - Unauthorized access is blocked - Code follows sp.constitution.md fully"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - User Registration and Authentication (Priority: P1)

A new user wants to create an account and authenticate with the system to access their personal task list. The user navigates to the signup page, enters their credentials, and receives a JWT token upon successful registration. They can then use this token to access protected task endpoints.

**Why this priority**: This is foundational functionality without which no other features can work. Users must be able to register and authenticate before they can manage tasks.

**Independent Test**: Can be fully tested by registering a new user via the signup endpoint and verifying that a valid JWT token is returned. This delivers the core authentication capability.

**Acceptance Scenarios**:

1. **Given** a user with valid credentials, **When** they submit a POST request to /auth/signup, **Then** they receive a 200 OK response with a JWT token
2. **Given** a registered user with valid credentials, **When** they submit a POST request to /auth/login, **Then** they receive a 200 OK response with a JWT token

---

### User Story 2 - Task Management (Priority: P1)

An authenticated user wants to create, view, update, and delete their personal tasks. The user can perform CRUD operations on tasks associated with their account, with the system ensuring they can only access their own tasks.

**Why this priority**: This is the core functionality of the todo application. Without task management, the application has no value.

**Independent Test**: Can be fully tested by creating a task via POST /tasks, retrieving it via GET /tasks/{id}, updating it via PUT /tasks/{id}, and deleting it via DELETE /tasks/{id}. This delivers the complete task lifecycle.

**Acceptance Scenarios**:

1. **Given** an authenticated user with a valid JWT, **When** they submit a POST request to /tasks with valid task data, **Then** a new task is created and returned with a 201 Created status
2. **Given** an authenticated user with existing tasks, **When** they submit a GET request to /tasks, **Then** they receive a list of their own tasks with a 200 OK status
3. **Given** an authenticated user with a task they own, **When** they submit a PUT request to /tasks/{id} with updated data, **Then** the task is updated and returned with a 200 OK status
4. **Given** an authenticated user with a task they own, **When** they submit a DELETE request to /tasks/{id}, **Then** the task is deleted and a 204 No Content status is returned

---

### User Story 3 - Task Completion Toggle (Priority: P2)

An authenticated user wants to mark tasks as completed or incomplete with a simple toggle action. The user can change the completion status of their tasks without needing to update the entire task object.

**Why this priority**: This enhances user experience by providing a quick way to update task status, which is a common operation in todo applications.

**Independent Test**: Can be fully tested by toggling the completion status of a task via PATCH /tasks/{id}/toggle and verifying the task's is_completed property changes. This delivers the convenience of quick status updates.

**Acceptance Scenarios**:

1. **Given** an authenticated user with an incomplete task, **When** they submit a PATCH request to /tasks/{id}/toggle, **Then** the task's is_completed status changes to true with a 200 OK status
2. **Given** an authenticated user with a completed task, **When** they submit a PATCH request to /tasks/{id}/toggle, **Then** the task's is_completed status changes to false with a 200 OK status

---

### User Story 4 - Secure Access Control (Priority: P1)

An unauthenticated user or a user attempting to access another user's tasks should be denied access. The system enforces proper authentication and authorization rules for all protected endpoints.

**Why this priority**: Security is critical for any application handling user data. Without proper access controls, the application is vulnerable to data breaches.

**Independent Test**: Can be fully tested by attempting to access protected endpoints without a valid JWT or with another user's JWT and verifying that access is denied with appropriate HTTP error codes. This delivers the security guarantee.

**Acceptance Scenarios**:

1. **Given** an unauthenticated user, **When** they submit a GET request to /tasks, **Then** they receive a 401 Unauthorized response
2. **Given** an authenticated user with a valid JWT, **When** they submit a GET request to /tasks/{id} for a task owned by another user, **Then** they receive a 403 Forbidden response

### Edge Cases

- What happens when a user attempts to create a task with invalid data?
- How does the system handle expired JWT tokens?
- What occurs when the database connection fails during an operation?
- How does the system handle concurrent requests from the same user?
- What happens when a user attempts to access a non-existent task?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST follow spec-driven development (no implementation without approved spec)
- **FR-002**: System MUST implement JWT authentication for all API endpoints
- **FR-003**: Users MUST be able to access only their own tasks (ownership enforcement)
- **FR-004**: System MUST use RESTful API design with /api/ prefix and JSON responses
- **FR-005**: System MUST store data in Neon PostgreSQL using SQLModel ORM
- **FR-006**: System MUST separate frontend, backend, database, and authentication concerns
- **FR-007**: System MUST handle errors explicitly and securely without exposing sensitive details
- **FR-008**: System MUST implement password hashing using bcrypt or equivalent
- **FR-009**: System MUST validate all inputs using Pydantic schemas
- **FR-010**: System MUST provide endpoints for user signup, login, and logout
- **FR-011**: System MUST provide endpoints for task CRUD operations (GET, POST, PUT, DELETE)
- **FR-012**: System MUST provide a PATCH endpoint to toggle task completion status
- **FR-013**: System MUST enforce proper HTTP status codes for all responses
- **FR-014**: System MUST configure CORS to allow requests from the frontend (localhost:3000)
- **FR-015**: System MUST implement proper token validation middleware
- **FR-016**: System MUST prevent SQL injection through ORM usage
- **FR-017**: System MUST handle JWT expiration gracefully
- **FR-018**: System MUST return consistent JSON responses across all endpoints

### Key Entities *(include if feature involves data)*

- **User**: Represents a registered user with unique email, hashed password, and creation timestamp
- **Task**: Represents a user's task with title, optional description, completion status, creation/update timestamps, and association to a user

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Backend runs without errors for at least 24 hours of continuous operation
- **SC-002**: Frontend successfully authenticates users with 99% success rate during testing
- **SC-003**: Tasks are created, fetched, updated, and deleted with 99% success rate during testing
- **SC-004**: Unauthorized access attempts are blocked with 100% success rate during security testing
- **SC-005**: API endpoints respond within 500ms under normal load conditions
- **SC-006**: All code follows the sp.constitution.md guidelines with 100% compliance
- **SC-007**: System handles at least 100 concurrent users without performance degradation
- **SC-008**: 95% of API requests return successful responses (2xx or 3xx status codes)
# Task API Troubleshooting Guide

This document explains how to debug and fix common issues with the task creation and fetching functionality.

## Common Issues and Solutions

### 1. HTTP 400 Bad Request Errors

#### Causes:
- Incorrect request payload format
- Missing required fields
- Invalid data types
- Malformed JSON

#### Solutions:
1. Verify the request payload matches the backend schema:
   ```json
   {
     "title": "Task title",
     "description": "Task description (optional)",
     "due_date": "2026-02-20T00:00:00"  // ISO format
   }
   ```

2. Check that all required fields are present (title is required)

3. Ensure dates are in the correct format (ISO 8601)

### 2. HTTP 307 Redirect Errors

#### Causes:
- Incorrect API endpoint URLs
- Missing trailing slashes in some configurations
- CORS misconfiguration

#### Solutions:
1. Ensure API endpoints match the backend routes:
   - POST /api/v1/tasks/ (with trailing slash)
   - GET /api/v1/tasks/ (with trailing slash)

2. Check that CORS is properly configured in the backend

### 3. CORS Errors

#### Symptoms:
- Browser console shows "Cross-Origin Request Blocked"
- Requests fail before reaching the backend

#### Solutions:
1. Verify that the backend allows requests from your frontend origin
2. Check that the `NEXT_PUBLIC_API_URL` environment variable is set correctly

## Debugging Steps

1. **Check Backend Status**: Ensure the backend is running on http://localhost:8000
2. **Verify Endpoints**: Use the API Debugging Tool to test all endpoints
3. **Check Network Tab**: Look for failed requests in browser DevTools
4. **Review Console**: Check for JavaScript errors in the browser console

## API Endpoint Reference

### Task Operations
- `GET /api/v1/tasks/` - Get all tasks with optional query params
- `POST /api/v1/tasks/` - Create a new task
- `GET /api/v1/tasks/{id}/` - Get a specific task
- `PUT /api/v1/tasks/{id}/` - Update a task
- `DELETE /api/v1/tasks/{id}/` - Delete a task

### Query Parameters for GET /api/v1/tasks/
- `sortBy`: Field to sort by (created_at, title, due_date, is_completed)
- `sortOrder`: Sort order (asc or desc)

## Environment Configuration

Make sure your `.env.local` file contains:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Testing the API

Use the built-in debugging tool in the TaskManager component to run automated tests of all API endpoints.
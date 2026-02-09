// frontend/src/lib/api.ts
import { Task } from '../types/task';
import { User } from '../types/user';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Helper function to get the auth token
const getAuthToken = (): string | null => {
  if (typeof window !== 'undefined') {
    return localStorage.getItem('authToken');
  }
  return null;
};

// Utility functions to transform between frontend and backend formats
const toBackendFormat = (task: Partial<Task>): any => {
  const backendTask: any = {};
  if ('title' in task) backendTask.title = task.title;
  if ('description' in task) backendTask.description = task.description;
  if ('dueDate' in task) backendTask.due_date = task.dueDate ? new Date(task.dueDate).toISOString() : null;
  if ('completed' in task) backendTask.is_completed = task.completed;
  return backendTask;
};

const toFrontendFormat = (task: any): Task => {
  return {
    id: task.id,
    title: task.title,
    description: task.description || undefined,
    completed: task.is_completed,
    userId: task.user_id || '',
    createdAt: new Date(task.created_at),
    updatedAt: task.updated_at ? new Date(task.updated_at) : new Date(task.created_at),
    dueDate: task.due_date ? new Date(task.due_date) : undefined,
  };
};

// Generic request function with JWT handling
const request = async (endpoint: string, options: RequestInit = {}) => {
  const url = `${API_BASE_URL}${endpoint}`;

  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
  };

  // Add JWT token if available
  const token = getAuthToken();
  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  const response = await fetch(url, {
    ...options,
    headers,
  });

  // If response is 401, remove token and redirect to login
  if (response.status === 401) {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('authToken');
      localStorage.removeItem('userData');
    }
    // In a real app, you would redirect to login page
    throw new Error('Unauthorized. Please log in again.');
  }

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.message || `HTTP error! status: ${response.status}`);
  }

  const responseData = await response.json();
  
  // Transform response data to frontend format if it's a task object
  if (endpoint.includes('/api/v1/tasks')) {
    if (Array.isArray(responseData)) {
      return responseData.map(toFrontendFormat);
    } else if (responseData.id) {
      return toFrontendFormat(responseData);
    }
  }
  
  return responseData;
};

// Authentication API functions
export const authApi = {
  register: async (userData: { email: string; password: string; name?: string }) => {
    return request('/api/v1/auth/register', {
      method: 'POST',
      body: JSON.stringify(userData),
    });
  },

  login: async (credentials: { email: string; password: string }) => {
    return request('/api/v1/auth/login', {
      method: 'POST',
      body: JSON.stringify(credentials),
    });
  },

  logout: async () => {
    return request('/api/v1/auth/logout', {
      method: 'POST',
    });
  },
};

// Task API functions
export const taskApi = {
  getAll: async (filters?: { completed?: boolean }, sortBy?: string, sortOrder?: 'asc' | 'desc'): Promise<Task[]> => {
    let url = '/api/v1/tasks/';  // Fixed trailing slash
    const queryParams = [];

    if (filters) {
      if (filters.completed !== undefined) {
        queryParams.push(`completed=${filters.completed}`);
      }
    }

    if (sortBy) {
      queryParams.push(`sortBy=${sortBy}`);
      queryParams.push(`sortOrder=${sortOrder || 'desc'}`);
    }

    if (queryParams.length > 0) {
      url += '?' + queryParams.join('&');
    }

    return request(url);
  },

  getById: async (id: string): Promise<Task> => {
    return request(`/api/v1/tasks/${id}/`);  // Fixed trailing slash
  },

  create: async (taskData: Omit<Task, 'id' | 'userId' | 'createdAt' | 'updatedAt'>): Promise<Task> => {
    const transformedData = toBackendFormat(taskData);

    return request('/api/v1/tasks/', {  // Fixed trailing slash
      method: 'POST',
      body: JSON.stringify(transformedData),
    });
  },

  update: async (id: string, taskData: Partial<Task>): Promise<Task> => {
    const transformedData = toBackendFormat(taskData);

    return request(`/api/v1/tasks/${id}/`, {  // Fixed trailing slash
      method: 'PUT',
      body: JSON.stringify(transformedData),
    });
  },

  delete: async (id: string): Promise<{ message: string }> => {
    return request(`/api/v1/tasks/${id}/`, {  // Fixed trailing slash
      method: 'DELETE',
    });
  },

  toggleComplete: async (id: string): Promise<Task> => {
    return request(`/api/v1/tasks/${id}/toggle`, {
      method: 'PATCH',
    });
  },
};

// User API functions
export const userApi = {
  getProfile: async (): Promise<User> => {
    return request('/api/v1/users/profile');
  },

  updateProfile: async (userData: Partial<User>): Promise<User> => {
    return request('/api/v1/users/profile', {
      method: 'PUT',
      body: JSON.stringify(userData),
    });
  },
};
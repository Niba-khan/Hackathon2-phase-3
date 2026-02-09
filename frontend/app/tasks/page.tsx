
// frontend/src/app/tasks/page.tsx
'use client';

import { useAuth } from '../../hooks/useAuth';
import ProtectedRoute from '../../components/auth/ProtectedRoute';
import TaskList from '../../components/tasks/TaskList';
import Link from 'next/link';

export default function TasksPage() {
  const { user } = useAuth();

  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-gray-50 py-8">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center mb-6">
            <h1 className="text-2xl font-bold text-gray-900">My Tasks</h1>
            <Link
              href="/tasks/new"
              className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
            >
              Create New Task
            </Link>
          </div>
          
          {user && (
            <div className="bg-white shadow overflow-hidden sm:rounded-md">
              <div className="px-4 py-5 sm:p-6">
                <TaskList userId={user.id} />
              </div>
            </div>
          )}
        </div>
      </div>
    </ProtectedRoute>
  );
}
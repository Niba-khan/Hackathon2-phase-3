// frontend/src/app/tasks/new/page.tsx
'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '../../../hooks/useAuth';
import ProtectedRoute from '../../../components/auth/ProtectedRoute';
import TaskForm from '../../../components/tasks/TaskForm';
import { taskApi } from '../../../lib/api';

export default function NewTaskPage() {
  const router = useRouter();
  const { user } = useAuth();
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (taskData: any) => {
    try {
      // Add the userId to the task data
      const taskWithUser = {
        ...taskData,
        userId: user?.id,
      };
      
      await taskApi.create(taskWithUser);
      router.push('/tasks');
      router.refresh(); // Refresh to update the task list
    } catch (err: any) {
      setError(err.message || 'Failed to create task');
    }
  };

  const handleCancel = () => {
    router.push('/tasks');
  };

  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-gray-50 py-8">
        <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="bg-white shadow sm:rounded-lg">
            <div className="px-4 py-5 sm:p-6">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">Create New Task</h2>
              
              {error && (
                <div className="rounded-md bg-red-50 p-4 mb-4">
                  <div className="text-sm text-red-700">{error}</div>
                </div>
              )}
              
              <TaskForm 
                onSubmit={handleSubmit} 
                onCancel={handleCancel} 
                submitText="Create Task" 
              />
            </div>
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
}
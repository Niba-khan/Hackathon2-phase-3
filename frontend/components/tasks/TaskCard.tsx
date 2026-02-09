// frontend/src/components/tasks/TaskCard.tsx
'use client';

import { useState } from 'react';
import { Task } from '@/types/task';
import { taskApi } from '@/lib/api';

interface TaskCardProps {
  task: Task;
  onUpdate: (updatedTask: Task) => void;
  onDelete: (taskId: string) => void;
  onToggleComplete?: () => void;
  onEdit?: () => void;
}

export default function TaskCard({ task, onUpdate, onDelete, onToggleComplete, onEdit }: TaskCardProps) {
  const [isDeleting, setIsDeleting] = useState(false);
  const [isToggling, setIsToggling] = useState(false);

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this task?')) {
      setIsDeleting(true);
      try {
        await taskApi.delete(task.id);
        onDelete(task.id);
      } catch (error) {
        alert('Failed to delete task');
      } finally {
        setIsDeleting(false);
      }
    }
  };

  const handleToggleComplete = async () => {
    setIsToggling(true);
    try {
      const updatedTask = await taskApi.toggleComplete(task.id);
      onUpdate(updatedTask);
    } catch (error) {
      alert('Failed to update task status');
    } finally {
      setIsToggling(false);
    }
    
    // Call the callback if provided
    if (onToggleComplete) {
      onToggleComplete();
    }
  };

  return (
    <div className={`border rounded-lg p-4 shadow-sm ${task.completed ? 'bg-green-50' : 'bg-white'}`}>
      <div className="flex justify-between items-start">
        <div>
          <h3 className={`text-lg font-medium ${task.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
            {task.title}
          </h3>
          {task.description && (
            <p className="mt-1 text-sm text-gray-500">{task.description}</p>
          )}
        </div>
        <div className="flex space-x-2">
          {onEdit && (
            <button
              onClick={onEdit}
              className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800"
            >
              Edit
            </button>
          )}
          <button
            onClick={handleToggleComplete}
            disabled={isToggling}
            className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
              task.completed
                ? 'bg-yellow-100 text-yellow-800'
                : 'bg-blue-100 text-blue-800'
            }`}
          >
            {isToggling ? 'Updating...' : task.completed ? 'Mark Pending' : 'Mark Complete'}
          </button>
          <button
            onClick={handleDelete}
            disabled={isDeleting}
            className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800"
          >
            {isDeleting ? 'Deleting...' : 'Delete'}
          </button>
        </div>
      </div>
      <div className="mt-2 flex items-center justify-between text-xs text-gray-500">
        <span>Created: {new Date(task.createdAt).toLocaleDateString()}</span>
        {task.dueDate && (
          <span>Due: {new Date(task.dueDate).toLocaleDateString()}</span>
        )}
      </div>
    </div>
  );
}
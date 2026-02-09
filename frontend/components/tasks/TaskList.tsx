// frontend/src/components/tasks/TaskList.tsx
'use client';

import { useState, useEffect } from 'react';
import { Task } from '../../types/task';
import { taskApi } from '../../lib/api';
import TaskCard from './TaskCard';
import FilterBar from './FilterBar';

interface TaskListProps {
  userId: string;
}

export default function TaskList({ userId }: TaskListProps) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [filter, setFilter] = useState('all');
  const [sort, setSort] = useState('newest');

  useEffect(() => {
    const fetchTasks = async () => {
      try {
        setLoading(true);
        
        // Map filter and sort to backend parameters
        let filters;
        if (filter === 'active') {
          filters = { completed: false };
        } else if (filter === 'completed') {
          filters = { completed: true };
        }
        
        let sortBy, sortOrder;
        switch (sort) {
          case 'newest':
            sortBy = 'createdAt';
            sortOrder = 'desc';
            break;
          case 'oldest':
            sortBy = 'createdAt';
            sortOrder = 'asc';
            break;
          case 'due-date':
            sortBy = 'dueDate';
            break;
          case 'title':
            sortBy = 'title';
            sortOrder = 'asc';
            break;
        }
        
        const tasksData = await taskApi.getAll(filters, sortBy, sortOrder as 'asc' | 'desc');
        setTasks(tasksData);
      } catch (err: any) {
        setError(err.message || 'Failed to fetch tasks');
      } finally {
        setLoading(false);
      }
    };

    if (userId) {
      fetchTasks();
    }
  }, [userId, filter, sort]);

  if (loading) {
    return (
      <div className="flex justify-center items-center h-32">
        <p>Loading tasks...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="rounded-md bg-red-50 p-4">
        <div className="text-sm text-red-700">Error: {error}</div>
      </div>
    );
  }

  if (tasks.length === 0) {
    return (
      <div>
        <FilterBar 
          onFilterChange={setFilter} 
          onSortChange={setSort} 
        />
        <div className="text-center py-8">
          <p className="text-gray-500">
            {filter === 'all' 
              ? 'No tasks yet. Create your first task!' 
              : filter === 'active' 
                ? 'No active tasks. Great job!' 
                : 'No completed tasks yet.'}
          </p>
        </div>
      </div>
    );
  }

  return (
    <div>
      <FilterBar 
        onFilterChange={setFilter} 
        onSortChange={setSort} 
      />
      <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {tasks.map((task) => (
          <TaskCard
            key={task.id}
            task={task}
            onUpdate={(updatedTask) => {
              setTasks(tasks.map(t => t.id === updatedTask.id ? updatedTask : t));
            }}
            onDelete={(deletedTaskId) => {
              setTasks(tasks.filter(t => t.id !== deletedTaskId));
            }}
            onEdit={() => {
              // If there's an edit handler in the parent component, call it
              // Otherwise, we can implement inline editing here
            }}
            onToggleComplete={() => {
              // Refresh the task list to reflect the change
              const updatedTask = tasks.find(t => t.id === task.id);
              if (updatedTask) {
                setTasks(tasks.map(t => t.id === updatedTask.id ? {...updatedTask, completed: !updatedTask.completed} : t));
              }
            }}
          />
        ))}
      </div>
    </div>
  );
}
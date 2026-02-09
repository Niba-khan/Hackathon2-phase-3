// frontend/src/components/tasks/TaskManager.tsx
'use client';

import { useState, useEffect } from 'react';
import { Task } from '../../types/task';
import { taskApi } from '../../lib/api';
import TaskForm from './TaskForm';
import TaskCard from './TaskCard';

export default function TaskManager() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showForm, setShowForm] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [sortBy, setSortBy] = useState<string>('created_at');
  const [sortOrder, setSortOrder] = useState<'asc' | 'desc'>('desc');

  // Load tasks on component mount
  useEffect(() => {
    fetchTasks();
  }, []);

  // Fetch tasks from backend
  const fetchTasks = async () => {
    try {
      setLoading(true);
      setError(null);
      
      // Fetch tasks with sorting parameters
      const tasksData = await taskApi.getAll({}, sortBy, sortOrder);
      setTasks(tasksData);
    } catch (err: any) {
      console.error('Error fetching tasks:', err);
      setError(err.message || 'Failed to fetch tasks');
    } finally {
      setLoading(false);
    }
  };

  // Create a new task
  const handleCreateTask = async (taskData: Partial<Task>) => {
    try {
      setError(null);
      
      // Create the task via API
      const newTask = await taskApi.create({
        title: taskData.title!,
        description: taskData.description,
        dueDate: taskData.dueDate,
        completed: false
      });
      
      // Add the new task to the list
      setTasks(prev => [...prev, newTask]);
      setShowForm(false);
    } catch (err: any) {
      console.error('Error creating task:', err);
      setError(err.message || 'Failed to create task');
    }
  };

  // Update an existing task
  const handleUpdateTask = async (taskId: string, taskData: Partial<Task>) => {
    try {
      setError(null);
      
      // Update the task via API
      const updatedTask = await taskApi.update(taskId, taskData);
      
      // Update the task in the list
      setTasks(prev => prev.map(task => 
        task.id === taskId ? updatedTask : task
      ));
      
      setEditingTask(null);
    } catch (err: any) {
      console.error('Error updating task:', err);
      setError(err.message || 'Failed to update task');
    }
  };

  // Delete a task
  const handleDeleteTask = async (taskId: string) => {
    try {
      setError(null);
      
      // Delete the task via API
      await taskApi.delete(taskId);
      
      // Remove the task from the list
      setTasks(prev => prev.filter(task => task.id !== taskId));
    } catch (err: any) {
      console.error('Error deleting task:', err);
      setError(err.message || 'Failed to delete task');
    }
  };

  // Toggle task completion
  const handleToggleComplete = async (taskId: string) => {
    try {
      setError(null);
      
      // Find the current task
      const currentTask = tasks.find(task => task.id === taskId);
      if (!currentTask) return;
      
      // Update the task with toggled completion status
      const updatedTask = await taskApi.update(taskId, {
        completed: !currentTask.completed
      });
      
      // Update the task in the list
      setTasks(prev => prev.map(task => 
        task.id === taskId ? updatedTask : task
      ));
    } catch (err: any) {
      console.error('Error toggling task completion:', err);
      setError(err.message || 'Failed to update task');
    }
  };

  // Handle form submission
  const handleSubmit = (taskData: Partial<Task>) => {
    if (editingTask) {
      handleUpdateTask(editingTask.id, taskData);
    } else {
      handleCreateTask(taskData);
    }
  };

  // Handle form cancellation
  const handleCancel = () => {
    setShowForm(false);
    setEditingTask(null);
  };

  // Handle sorting change
  const handleSortChange = (field: string, order: 'asc' | 'desc') => {
    setSortBy(field);
    setSortOrder(order);
  };

  // Auto-create sample task if no tasks exist
  useEffect(() => {
    if (!loading && tasks.length === 0) {
      const createSampleTask = async () => {
        try {
          const sampleTask = await taskApi.create({
            title: "Sample Task",
            description: "This is an auto-created task",
            dueDate: new Date("2026-02-20"),
            completed: false
          });
          
          setTasks([sampleTask]);
        } catch (err) {
          console.log("Could not create sample task:", err);
        }
      };
      
      createSampleTask();
    }
  }, [loading, tasks.length]);

  return (
    <div className="max-w-4xl mx-auto p-4">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold text-gray-800">Task Manager</h1>
        <button
          onClick={() => {
            setEditingTask(null);
            setShowForm(true);
          }}
          className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
        >
          Add Task
        </button>
      </div>

      {/* Error message */}
      {error && (
        <div className="rounded-md bg-red-50 p-4 mb-4">
          <div className="text-sm text-red-700">Error: {error}</div>
        </div>
      )}

      {/* Sorting controls */}
      <div className="mb-4 flex space-x-4">
        <div>
          <label htmlFor="sortBy" className="block text-sm font-medium text-gray-700 mb-1">
            Sort By
          </label>
          <select
            id="sortBy"
            value={sortBy}
            onChange={(e) => handleSortChange(e.target.value, sortOrder)}
            className="mt-1 block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm rounded-md"
          >
            <option value="created_at">Created At</option>
            <option value="title">Title</option>
            <option value="due_date">Due Date</option>
            <option value="is_completed">Completion Status</option>
          </select>
        </div>
        <div>
          <label htmlFor="sortOrder" className="block text-sm font-medium text-gray-700 mb-1">
            Order
          </label>
          <select
            id="sortOrder"
            value={sortOrder}
            onChange={(e) => handleSortChange(sortBy, e.target.value as 'asc' | 'desc')}
            className="mt-1 block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm rounded-md"
          >
            <option value="desc">Descending</option>
            <option value="asc">Ascending</option>
          </select>
        </div>
      </div>

      {/* Loading indicator */}
      {loading && (
        <div className="flex justify-center items-center h-32">
          <p>Loading tasks...</p>
        </div>
      )}

      {/* Task form */}
      {showForm && (
        <div className="mb-6 p-4 border border-gray-200 rounded-lg bg-gray-50">
          <h2 className="text-lg font-medium text-gray-800 mb-4">
            {editingTask ? 'Edit Task' : 'Create New Task'}
          </h2>
          <TaskForm
            task={editingTask || undefined}
            onSubmit={handleSubmit}
            onCancel={handleCancel}
            submitText={editingTask ? 'Update Task' : 'Create Task'}
          />
        </div>
      )}

      {/* Task list */}
      {!loading && tasks.length === 0 ? (
        <div className="text-center py-12">
          <p className="text-gray-500 text-lg">No tasks yet. Create your first task!</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {tasks.map((task) => (
            <TaskCard
              key={task.id}
              task={task}
              onUpdate={(updatedTask) => {
                setTasks(tasks.map(t => t.id === updatedTask.id ? updatedTask : t));
              }}
              onDelete={() => handleDeleteTask(task.id)}
              onToggleComplete={() => handleToggleComplete(task.id)}
              onEdit={() => {
                setEditingTask(task);
                setShowForm(true);
              }}
            />
          ))}
        </div>
      )}

      {/* Refresh button */}
      <div className="mt-6 text-center">
        <button
          onClick={fetchTasks}
          disabled={loading}
          className={`inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white ${
            loading ? 'bg-gray-400' : 'bg-indigo-600 hover:bg-indigo-700'
          } focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500`}
        >
          {loading ? 'Refreshing...' : 'Refresh Tasks'}
        </button>
      </div>
    </div>
  );
}
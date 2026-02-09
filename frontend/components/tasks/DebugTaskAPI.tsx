// frontend/src/components/tasks/DebugTaskAPI.tsx
'use client';

import { useState } from 'react';
import { taskApi } from '../../lib/api';

export default function DebugTaskAPI() {
  const [logs, setLogs] = useState<string[]>([]);
  const [isTesting, setIsTesting] = useState(false);

  const addLog = (message: string) => {
    const timestamp = new Date().toLocaleTimeString();
    setLogs(prev => [...prev, `[${timestamp}] ${message}`]);
  };

  const testAPI = async () => {
    setIsTesting(true);
    setLogs([]);
    
    try {
      addLog('Starting API test...');
      
      // Test creating a sample task
      addLog('Attempting to create a sample task...');
      const newTask = await taskApi.create({
        title: "Debug Task",
        description: "This is a debug task created to test the API",
        dueDate: new Date("2026-02-20"),
        completed: false
      });
      
      addLog(`✓ Created task with ID: ${newTask.id}`);
      
      // Test fetching tasks
      addLog('Attempting to fetch all tasks...');
      const tasks = await taskApi.getAll();
      addLog(`✓ Fetched ${tasks.length} tasks`);
      
      // Test updating the task
      addLog('Attempting to update the task...');
      const updatedTask = await taskApi.update(newTask.id, {
        title: "Updated Debug Task",
        completed: true
      });
      
      addLog(`✓ Updated task: ${updatedTask.title}`);
      
      // Test deleting the task
      addLog('Attempting to delete the task...');
      await taskApi.delete(newTask.id);
      addLog(`✓ Deleted task with ID: ${newTask.id}`);
      
      addLog('✓ All API tests completed successfully!');
    } catch (error: any) {
      addLog(`✗ Error during API test: ${error.message}`);
      console.error('API Test Error:', error);
    } finally {
      setIsTesting(false);
    }
  };

  const clearLogs = () => {
    setLogs([]);
  };

  return (
    <div className="p-4 border border-gray-200 rounded-lg bg-gray-50 mt-4">
      <h3 className="text-lg font-medium text-gray-800 mb-2">API Debugging Tool</h3>
      <div className="flex space-x-2 mb-4">
        <button
          onClick={testAPI}
          disabled={isTesting}
          className={`inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white ${
            isTesting ? 'bg-gray-400' : 'bg-indigo-600 hover:bg-indigo-700'
          } focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500`}
        >
          {isTesting ? 'Testing...' : 'Run API Test'}
        </button>
        <button
          onClick={clearLogs}
          className="inline-flex items-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md shadow-sm text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
        >
          Clear Logs
        </button>
      </div>
      
      {logs.length > 0 && (
        <div className="mt-4">
          <h4 className="text-md font-medium text-gray-700 mb-2">Test Logs:</h4>
          <div className="bg-white p-3 rounded border max-h-60 overflow-y-auto">
            {logs.map((log, index) => (
              <div key={index} className="text-sm font-mono text-gray-800 py-1 border-b border-gray-100 last:border-0">
                {log}
              </div>
            ))}
          </div>
        </div>
      )}
      
      <div className="mt-4 text-sm text-gray-600">
        <h4 className="font-medium mb-1">Troubleshooting Tips:</h4>
        <ul className="list-disc pl-5 space-y-1">
          <li>Check that your backend is running on http://localhost:8000</li>
          <li>Verify that CORS is properly configured for http://localhost:3000</li>
          <li>Ensure you have valid authentication tokens if required</li>
          <li>Check browser console for network errors</li>
          <li>Verify the API endpoints match between frontend and backend</li>
        </ul>
      </div>
    </div>
  );
}
// frontend/src/components/tasks/SortControls.tsx
'use client';

import { useState } from 'react';

interface SortControlsProps {
  onSortChange: (sortOption: { field: string; direction: 'asc' | 'desc' }) => void;
}

export default function SortControls({ onSortChange }: SortControlsProps) {
  const [sortField, setSortField] = useState('createdAt');
  const [sortDirection, setSortDirection] = useState<'asc' | 'desc'>('desc');

  const handleFieldChange = (field: string) => {
    setSortField(field);
    onSortChange({ field, direction: sortDirection });
  };

  const handleDirectionChange = () => {
    const newDirection = sortDirection === 'asc' ? 'desc' : 'asc';
    setSortDirection(newDirection);
    onSortChange({ field: sortField, direction: newDirection });
  };

  return (
    <div className="flex items-center space-x-4">
      <div className="flex items-center">
        <label htmlFor="sort-field" className="mr-2 text-sm text-gray-600">
          Sort by:
        </label>
        <select
          id="sort-field"
          value={sortField}
          onChange={(e) => handleFieldChange(e.target.value)}
          className="border border-gray-300 rounded-md px-3 py-1.5 text-sm focus:outline-none focus:ring-1 focus:ring-indigo-500 focus:border-indigo-500"
        >
          <option value="createdAt">Created Date</option>
          <option value="updatedAt">Updated Date</option>
          <option value="dueDate">Due Date</option>
          <option value="title">Title</option>
          <option value="completed">Status</option>
        </select>
      </div>
      
      <button
        onClick={handleDirectionChange}
        className="flex items-center px-3 py-1.5 text-sm bg-gray-100 text-gray-700 rounded-md hover:bg-gray-200"
      >
        {sortDirection === 'asc' ? '↑ Asc' : '↓ Desc'}
      </button>
    </div>
  );
}
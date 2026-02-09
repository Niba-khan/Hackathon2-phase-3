// frontend/src/components/tasks/FilterBar.tsx
'use client';

import { useState } from 'react';

interface FilterBarProps {
  onFilterChange: (filter: string) => void;
  onSortChange: (sort: string) => void;
}

export default function FilterBar({ onFilterChange, onSortChange }: FilterBarProps) {
  const [selectedFilter, setSelectedFilter] = useState('all');
  const [selectedSort, setSelectedSort] = useState('newest');

  const handleFilterChange = (filter: string) => {
    setSelectedFilter(filter);
    onFilterChange(filter);
  };

  const handleSortChange = (sort: string) => {
    setSelectedSort(sort);
    onSortChange(sort);
  };

  return (
    <div className="flex flex-col sm:flex-row gap-4 p-4 bg-white border rounded-lg shadow-sm">
      <div className="flex flex-wrap gap-2">
        <button
          onClick={() => handleFilterChange('all')}
          className={`px-3 py-1.5 text-sm rounded-md ${
            selectedFilter === 'all'
              ? 'bg-indigo-100 text-indigo-700'
              : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
          }`}
        >
          All Tasks
        </button>
        <button
          onClick={() => handleFilterChange('active')}
          className={`px-3 py-1.5 text-sm rounded-md ${
            selectedFilter === 'active'
              ? 'bg-indigo-100 text-indigo-700'
              : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
          }`}
        >
          Active
        </button>
        <button
          onClick={() => handleFilterChange('completed')}
          className={`px-3 py-1.5 text-sm rounded-md ${
            selectedFilter === 'completed'
              ? 'bg-indigo-100 text-indigo-700'
              : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
          }`}
        >
          Completed
        </button>
      </div>
      
      <div className="flex items-center">
        <label htmlFor="sort-select" className="mr-2 text-sm text-gray-600">
          Sort by:
        </label>
        <select
          id="sort-select"
          value={selectedSort}
          onChange={(e) => handleSortChange(e.target.value)}
          className="border border-gray-300 rounded-md px-3 py-1.5 text-sm focus:outline-none focus:ring-1 focus:ring-indigo-500 focus:border-indigo-500"
        >
          <option value="newest">Newest First</option>
          <option value="oldest">Oldest First</option>
          <option value="due-date">Due Date</option>
          <option value="title">Title (A-Z)</option>
        </select>
      </div>
    </div>
  );
}
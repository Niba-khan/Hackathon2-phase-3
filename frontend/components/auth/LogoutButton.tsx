// frontend/src/components/auth/LogoutButton.tsx
'use client';

import { useRouter } from 'next/navigation';
import { useAuth } from '../../hooks/useAuth';
import { authApi } from '../../lib/api';

interface LogoutButtonProps {
  className?: string;
}

export default function LogoutButton({ className = '' }: LogoutButtonProps) {
  const { logout } = useAuth();
  const router = useRouter();

  const handleLogout = async () => {
    try {
      // Call the backend logout endpoint
      await authApi.logout();
    } catch (error) {
      console.error('Logout error:', error);
      // Even if backend logout fails, we should still clear local data
    } finally {
      // Clear local authentication data
      logout();
      // Redirect to login page
      router.push('/login');
      router.refresh(); // Refresh to update auth state
    }
  };

  return (
    <button
      onClick={handleLogout}
      className={`px-4 py-2 text-sm font-medium text-white bg-red-600 rounded-md hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 ${className}`}
    >
      Logout
    </button>
  );
}
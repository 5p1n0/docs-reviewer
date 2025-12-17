import React from 'react';

interface PageHeaderProps {
  userName: string;
}

export function PageHeader({ userName }: PageHeaderProps) {
  return (
    <div className="mb-8">
      <h1 className="text-gray-900 mb-2">Welcome back, {userName}!</h1>
      <p className="text-gray-600">Continue learning from where you left off</p>
    </div>
  );
}

import React from 'react';

interface ErrorContentProps {
  title: string;
  message: string;
}

export function ErrorContent({ title, message }: ErrorContentProps) {
  return (
    <div className="text-center mb-8">
      <h1 className="text-gray-900 mb-3">{title}</h1>
      <p className="text-gray-600 max-w-md mx-auto">{message}</p>
    </div>
  );
}

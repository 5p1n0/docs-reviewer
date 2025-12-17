import React from 'react';
import { ErrorIllustration } from './error-illustration';
import { ErrorContent } from './error-content';
import { ErrorActions } from './error-actions';

interface NotFoundPageUIProps {
  title: string;
  message: string;
  onGoHome: () => void;
}

export function NotFoundPageUI({ title, message, onGoHome }: NotFoundPageUIProps) {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-4">
      <div className="max-w-2xl w-full">
        <ErrorIllustration />
        <ErrorContent title={title} message={message} />
        <ErrorActions onGoHome={onGoHome} />
      </div>
    </div>
  );
}

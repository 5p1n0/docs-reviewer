import React from 'react';
import LoginForm from '../components/LoginForm';

const Auth: React.FC = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-500 to-purple-600 flex items-center justify-center p-4">
      <div className="bg-white rounded-lg shadow-2xl w-full max-w-md">
        {/* Header */}
        <div className="bg-gradient-to-r from-blue-500 to-purple-600 px-6 py-8 text-white text-center">
          <h1 className="text-3xl font-bold mb-2">Docs Reviewer</h1>
          <p className="text-blue-100">Document Review Platform</p>
        </div>

        {/* Form Content */}
        <div className="p-6">
          <LoginForm />
        </div>
      </div>
    </div>
  );
};

export default Auth;

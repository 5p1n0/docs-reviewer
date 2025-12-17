import React, { useState } from 'react';
import { Input, Button } from '@docs-reviewer/core';
import { useNavigate } from 'react-router-dom';

interface FormContentProps {
  onSubmit: (email: string) => void;
  helpText: string;
}

const FormContent = ({ onSubmit, helpText }: FormContentProps) => {
  const [email, setEmail] = useState('');
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    if (!email.match(/^[^@\s]+@[^@\s]+\.[^@\s]+$/)) {
      setError('Please enter a valid email address');
      return;
    }

    setError('');
    onSubmit(email);
    navigate('/courses', { state: { userName: email.split('@')[0] } });
  
  };

  return (
    <form onSubmit={handleSubmit} className="bg-white rounded-lg shadow-sm border border-gray-200 p-8">
      <Input
        type="email"
        id="email"
        label="Email address"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        required
        placeholder="Enter your email"
      />

      {error && <p className="text-red-500 text-sm mt-2">{error}</p>}

      <Button type="submit" fullWidth>
        Submit
      </Button>

      <p className="text-gray-500 text-center mt-4 text-sm">
        {helpText}
      </p>
    </form>
  );
};

export default FormContent;
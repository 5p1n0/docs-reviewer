import React from 'react';

interface FormHeaderProps {
  title: string;
  subtitle: string;
}

const FormHeader = ({ title, subtitle }: FormHeaderProps) => {
  return (
    <div className="text-center mb-8">
      <h1 className="text-gray-900 mb-2">{title}</h1>
      <h2 className="text-gray-600">{subtitle}</h2>
    </div>
  );
};

export default FormHeader;

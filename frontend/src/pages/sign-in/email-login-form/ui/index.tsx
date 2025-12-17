import FormHeader from './form-header';
import FormContent from './form-content';

interface EmailLoginFormUIProps {
  title: string;
  subtitle: string;
  helpText: string;
  onSubmit: (email: string) => void;
}

const EmailLoginFormUI = ({ title, subtitle, helpText, onSubmit }: EmailLoginFormUIProps) => {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-4">
      <div className="w-full max-w-md">
        <FormHeader title={title} subtitle={subtitle} />
        <FormContent onSubmit={onSubmit} helpText={helpText} />
      </div>
    </div>
  );
};

export default EmailLoginFormUI;

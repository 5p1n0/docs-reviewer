import EmailLoginFormUI from './ui';
import { EmailLoginFormProps } from './shared/types';

const EmailLoginForm = ({
  onSubmit,
  title = 'Welcome Back',
  subtitle = 'Sign in to your account',
  helpText = "We'll send you a secure link to access your account."
}: EmailLoginFormProps) => {
  const handleSubmit = (email: string) => {
    console.log('Email submitted:', email);
    if (onSubmit) {
      onSubmit(email);
    }
  };

  return (
    <EmailLoginFormUI
      title={title}
      subtitle={subtitle}
      helpText={helpText}
      onSubmit={handleSubmit}
    />
  );
};

export default EmailLoginForm;

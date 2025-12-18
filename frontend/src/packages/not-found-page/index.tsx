import { NotFoundPageUI } from './ui';
import { NotFoundPageProps } from './shared/types';

import { useNavigate } from 'react-router-dom';

export function NotFoundPage({
  onGoHome,
  title = 'Page Not Found',
  message = "The page you're looking for doesn't exist or has been moved. Please check the URL or return to the homepage."
}: NotFoundPageProps) {
  let navigate = useNavigate();
  const handleGoHome = () => {
    if (onGoHome) {
      onGoHome();
    } else {
      navigate('/');
    }
  };

  return (
    <NotFoundPageUI
      title={title}
      message={message}
      onGoHome={handleGoHome}
    />
  );
}

import { NotFoundPageUI } from './ui';
import { NotFoundPageProps } from './shared/types';

export function NotFoundPage({
  onGoHome,
  title = 'Page Not Found',
  message = "The page you're looking for doesn't exist or has been moved. Please check the URL or return to the homepage."
}: NotFoundPageProps) {
  const handleGoHome = () => {
    if (onGoHome) {
      onGoHome();
    } else {
      console.log('Navigate to home');
      // Default behavior - in a real app this would navigate to home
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

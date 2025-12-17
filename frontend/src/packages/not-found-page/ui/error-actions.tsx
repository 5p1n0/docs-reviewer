import { Button } from '@docs-reviewer/core';

interface ErrorActionsProps {
  onGoHome: () => void;
}

export function ErrorActions({ onGoHome }: ErrorActionsProps) {
  return (
    <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
      <Button onClick={onGoHome} variant="primary" className="gap-2 inline-flex items-center">
        Go to Homepage
      </Button>
      <Button onClick={() => window.history.back()} variant="secondary" className="gap-2 inline-flex items-center">
        Go Back
      </Button>
    </div>
  );
}

interface PageHeaderProps {
  title: string;
  description: string;
  onBack?: () => void;
}

const PageHeader = ({ title, description, onBack }: PageHeaderProps) => {
  return (
    <div className="mb-8">
      {onBack && (
        <button
          onClick={onBack}
          className="flex items-center gap-2 text-gray-600 hover:text-gray-900 mb-4"
        >
          Back to Courses
        </button>
      )}
      <h1 className="mb-3">{title}</h1>
      <p className="text-gray-600">{description}</p>
    </div>
  );
};

export default PageHeader;

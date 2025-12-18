import { CourseContent } from '../shared/types';

interface ContentItemProps {
  content: CourseContent;
  showMarkButton?: boolean;
  onMarkComplete?: (contentId: string) => void;
}

const ContentItem = ({ content, showMarkButton, onMarkComplete }: ContentItemProps) => {

  return (
    <div className="flex items-center justify-between py-3 px-4 hover:bg-gray-50 rounded-lg">
      <div className="flex items-center gap-3 flex-1">
        <div className={`p-2 rounded ${content.type === 'pdf' ? 'bg-red-100' : 'bg-blue-100'}`}>
        </div>
        <div className="flex-1">
          <h3 className="text-sm">{content.title}</h3>
          {content.duration && (
            <p className="text-xs text-gray-500">{content.duration}</p>
          )}
        </div>
      </div>
      {showMarkButton && onMarkComplete ? (
        <button
          onClick={() => onMarkComplete(content.id)}
          className="px-3 py-1.5 bg-green-600 text-white rounded hover:bg-green-700 transition-colors text-sm flex items-center gap-1.5"
        >
          Mark as Seen
        </button>
      ) : (
        <div className="flex items-center gap-1.5 text-green-600">
          <span className="text-sm">Completed</span>
        </div>
      )}
    </div>
  );
};

export default ContentItem;

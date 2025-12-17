import { CourseDetailData } from '../shared/types';
import PageHeader from './page-header';
import ContentSections from './content-sections';

interface CourseDetailUIProps {
  courseData: CourseDetailData;
  onMarkComplete?: (contentId: string) => void;
  onBack?: () => void;
}

const CourseDetailUI = ({ courseData, onMarkComplete, onBack }: CourseDetailUIProps) => {
  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-4xl mx-auto px-4 py-8">
        <PageHeader
          title={courseData.title}
          description={courseData.description}
          onBack={onBack}
        />
        <div className="bg-white rounded-lg shadow-sm p-6">
          <ContentSections
            contents={courseData.contents}
            onMarkComplete={onMarkComplete}
          />
        </div>
      </div>
    </div>
  );
};

export default CourseDetailUI;

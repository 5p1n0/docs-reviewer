
import { useState } from 'react';
import { CourseDetailProps } from './shared/types';
import { getCourseContent } from './data/get-course-content';
import CourseDetailUI from './ui';

const CourseContent = ({ courseId, onContentComplete, onBack }: CourseDetailProps) => {
  const [courseData, setCourseData] = useState(() => getCourseContent(courseId));
  const handleMarkComplete = (contentId: string) => {
    setCourseData((prev) => ({
      ...prev,
      contents: prev.contents.map((content) =>
        content.id === contentId
          ? { ...content, completed: true }
          : content
      ),
    }));
    
    onContentComplete?.(contentId);
  };

  return (
    <CourseDetailUI
      courseData={courseData}
      onMarkComplete={handleMarkComplete}
      onBack={onBack}
    />
  );
};

export default CourseContent;

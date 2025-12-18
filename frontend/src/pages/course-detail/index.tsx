import { useParams, useNavigate } from 'react-router-dom';
import CourseContent from '@docs-reviewer/course-content';

const CourseDetail = () => {
  const { courseId } = useParams();
  const navigate = useNavigate();

  const handleBack = () => {
    navigate('/courses');
  };

  return (
    <CourseContent courseId={courseId ?? "1"} onBack={handleBack} />
  );
};

export default CourseDetail;

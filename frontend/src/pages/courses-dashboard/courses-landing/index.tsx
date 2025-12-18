import { CoursesLandingUI } from './ui';
import { CoursesLandingProps } from './shared/types';
import { useNavigate } from 'react-router-dom';

export const CoursesLanding = ({ userName = 'Student' }: CoursesLandingProps) => {
  let navigate = useNavigate();

  const handleContinueCourse = (courseId: string) => {
    navigate(`/courses/detail/${courseId}`);
  };

  return (
    <CoursesLandingUI
      userName={userName}
      onContinueCourse={handleContinueCourse}
    />
  );
}

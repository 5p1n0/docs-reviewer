import { CoursesLandingUI } from './ui';
import { CoursesLandingProps } from './shared/types';

export const CoursesLanding = ({ userName = 'Student' }: CoursesLandingProps) => {
  const handleContinueCourse = (courseId: string) => {
    console.log('Continue course:', courseId);
    // Handle navigation to course
  };

  return (
    <CoursesLandingUI
      userName={userName}
      onContinueCourse={handleContinueCourse}
    />
  );
}

import { useState, useEffect } from 'react';
import { PageHeader } from './page-header';
import CoursesGrid from './courses-grid';
import { Course } from '../shared/types';
import { getCourses } from '../data/get-courses';

interface CoursesLandingUIProps {
  userName: string;
  onContinueCourse: (courseId: string) => void;
}

export function CoursesLandingUI({ userName, onContinueCourse }: CoursesLandingUIProps) {
  const [courses, setCourses] = useState<Course[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getCourses().then((data) => {
      setCourses(data);
      setLoading(false);
    });
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <p className="text-gray-500">Loading your courses...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 py-8">
        <PageHeader userName={userName} />
        <CoursesGrid courses={courses} onContinueCourse={onContinueCourse} />
      </div>
    </div>
  );
}

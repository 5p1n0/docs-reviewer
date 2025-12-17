import { Card, Button } from '@docs-reviewer/core';
import { Course } from '../shared/types';
import ImageWithFallback from './image-with-fallback';

interface CourseCardProps {
  course: Course;
  onContinue: (courseId: string) => void;
}

const CourseCard = ({ course, onContinue }: CourseCardProps) => {
  return (
    <Card className="hover:shadow-md transition-shadow">
      <ImageWithFallback
        src={`https://source.unsplash.com/400x200/?${course.thumbnail}`}
        alt={course.title}
        className="w-full h-48 object-cover"
      />
      <div className="p-6">
        <div className="flex items-center justify-between mb-2">
          <span className="text-sm text-blue-600">{course.category}</span>
          <span className="text-sm text-gray-500">{course.duration}</span>
        </div>
        
        <h3 className="text-gray-900 mb-2">{course.title}</h3>
        <p className="text-gray-600 text-sm mb-4">{course.description}</p>
        
        <div className="mb-4">
          <div className="flex items-center justify-between text-sm mb-1">
            <span className="text-gray-600">Progress</span>
            <span className="text-gray-900">{course.progress}%</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div
              className="bg-blue-600 h-2 rounded-full transition-all"
              style={{ width: `${course.progress}%` }}
            />
          </div>
        </div>
        
        <div className="flex items-center justify-between">
          <Button 
            variant="primary" 
            onClick={() => onContinue(course.id)}
            className="text-sm"
          >
            {course.progress > 0 ? 'Continue' : 'Start'}
          </Button>
        </div>
      </div>
    </Card>
  );
};

export default CourseCard;

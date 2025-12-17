import { Course } from '../shared/types';

// Mock data - in a real app this would be an API call
export async function getCourses(): Promise<Course[]> {
  return Promise.resolve([
    {
      id: '1',
      title: 'Advanced React Patterns',
      description: 'Learn advanced React patterns including compound components, render props, and hooks.',
      instructor: 'Sarah Johnson',
      progress: 65,
      thumbnail: 'react-course',
      category: 'Development',
      duration: '8 hours'
    },
    {
      id: '2',
      title: 'UI/UX Design Fundamentals',
      description: 'Master the principles of user interface and user experience design.',
      instructor: 'Michael Chen',
      progress: 30,
      thumbnail: 'design-course',
      category: 'Design',
      duration: '6 hours'
    },
    {
      id: '3',
      title: 'TypeScript Deep Dive',
      description: 'Comprehensive guide to TypeScript from basics to advanced types.',
      instructor: 'Emma Williams',
      progress: 90,
      thumbnail: 'typescript-course',
      category: 'Development',
      duration: '10 hours'
    },
    {
      id: '4',
      title: 'Project Management Essentials',
      description: 'Learn agile methodologies and effective project management techniques.',
      instructor: 'David Rodriguez',
      progress: 15,
      thumbnail: 'management-course',
      category: 'Business',
      duration: '5 hours'
    }
  ]);
}

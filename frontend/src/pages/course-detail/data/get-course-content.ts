import { CourseDetailData } from '../shared/types';

export function getCourseContent(courseId: string): CourseDetailData {
  // Mock data - in a real app, this would fetch from an API
  return {
    id: courseId,
    title: 'Introduction to React',
    description: 'Learn the fundamentals of React including components, hooks, state management, and building modern user interfaces. This comprehensive course will take you from beginner to confident React developer.',
    contents: [
      {
        id: '1',
        title: 'Getting Started with React',
        type: 'video',
        duration: '15 min',
        url: '#',
        completed: false,
      },
      {
        id: '2',
        title: 'React Components Guide',
        type: 'pdf',
        duration: '8 pages',
        url: '#',
        completed: false,
      },
      {
        id: '3',
        title: 'Understanding Hooks',
        type: 'video',
        duration: '22 min',
        url: '#',
        completed: false,
      },
      {
        id: '4',
        title: 'State Management Patterns',
        type: 'pdf',
        duration: '12 pages',
        url: '#',
        completed: false,
      },
      {
        id: '5',
        title: 'Welcome to React',
        type: 'video',
        duration: '5 min',
        url: '#',
        completed: true,
      },
      {
        id: '6',
        title: 'Course Overview',
        type: 'pdf',
        duration: '3 pages',
        url: '#',
        completed: true,
      },
    ],
  };
}

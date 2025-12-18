import { CourseDetailData } from '../shared/types';

export function getCourseContent(courseId: string): CourseDetailData {
  switch (courseId) {
    case '1': // React
      return {
        id: '1',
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
        ],
      };

    case '2': // UX/UI
      return {
        id: '2',
        title: 'UX/UI Design Fundamentals',
        description: 'Explore the principles of user experience and user interface design. Learn how to create intuitive, user-friendly designs that enhance the user journey.',
        contents: [
          {
            id: '1',
            title: 'Introduction to UX/UI',
            type: 'video',
            duration: '10 min',
            url: '#',
            completed: false,
          },
          {
            id: '2',
            title: 'Designing for Accessibility',
            type: 'pdf',
            duration: '6 pages',
            url: '#',
            completed: false,
          },
          {
            id: '3',
            title: 'Wireframing Basics',
            type: 'video',
            duration: '18 min',
            url: '#',
            completed: false,
          },
          {
            id: '4',
            title: 'Prototyping Tools',
            type: 'pdf',
            duration: '10 pages',
            url: '#',
            completed: false,
          },
        ],
      };

    case '3': // Typescript
      return {
        id: '3',
        title: 'Mastering Typescript',
        description: 'Learn how to use Typescript to write safer, more maintainable code. This course covers everything from basic types to advanced features like generics and decorators.',
        contents: [
          {
            id: '1',
            title: 'Introduction to Typescript',
            type: 'video',
            duration: '12 min',
            url: '#',
            completed: false,
          },
          {
            id: '2',
            title: 'Working with Types',
            type: 'pdf',
            duration: '9 pages',
            url: '#',
            completed: false,
          },
          {
            id: '3',
            title: 'Advanced Typescript Features',
            type: 'video',
            duration: '20 min',
            url: '#',
            completed: false,
          },
          {
            id: '4',
            title: 'Typescript and React',
            type: 'pdf',
            duration: '7 pages',
            url: '#',
            completed: false,
          },
        ],
      };

    case '4': // Project Management
      return {
        id: '4',
        title: 'Project Management Essentials',
        description: 'Discover the key principles of project management, including planning, execution, and monitoring. Learn how to manage projects effectively and deliver results.',
        contents: [
          {
            id: '1',
            title: 'Introduction to Project Management',
            type: 'video',
            duration: '14 min',
            url: '#',
            completed: false,
          },
          {
            id: '2',
            title: 'Agile Methodologies',
            type: 'pdf',
            duration: '11 pages',
            url: '#',
            completed: false,
          },
          {
            id: '3',
            title: 'Risk Management Strategies',
            type: 'video',
            duration: '16 min',
            url: '#',
            completed: false,
          },
          {
            id: '4',
            title: 'Effective Communication',
            type: 'pdf',
            duration: '8 pages',
            url: '#',
            completed: false,
          },
        ],
      };

    default:
      return {
        id: courseId,
        title: 'Unknown Course',
        description: 'This course does not exist.',
        contents: [],
      };
  }
}

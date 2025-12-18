export type ContentType = 'pdf' | 'video';

export interface CourseContent {
  id: string;
  title: string;
  type: ContentType;
  duration?: string;
  url: string;
  completed: boolean;
}

export interface CourseDetailData {
  id: string;
  title: string;
  description: string;
  contents: CourseContent[];
}

export interface CourseDetailProps {
  courseId: string;
  onContentComplete?: (contentId: string) => void;
  onBack?: () => void;
}

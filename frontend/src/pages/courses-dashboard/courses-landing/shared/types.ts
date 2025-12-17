export interface Course {
  id: string;
  title: string;
  description: string;
  instructor: string;
  progress: number;
  thumbnail: string;
  category: string;
  duration: string;
}

export interface CoursesLandingProps {
  userName?: string;
}

import { CoursesLanding } from "@docs-reviewer/courses-landing";
import { useLocation } from "react-router-dom";

const CoursesDashboard = () => {
  const location = useLocation();
  const userName = location.state?.userName || "Dummy";

  return (
    <CoursesLanding userName={userName} />
  );
};

export default CoursesDashboard;
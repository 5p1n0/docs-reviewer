import { createRoot } from "react-dom/client";
import { createBrowserRouter, RouterProvider } from "react-router-dom";

import SignIn from "@docs-reviewer/sign-in-page";
import CoursesDashboard from "@docs-reviewer/courses-dashboard-page";
import CourseDetail from "@docs-reviewer/course-detail-page";
import { NotFoundPage } from "@docs-reviewer/not-found-page";

/**
 * Router setup.
 */
const router = createBrowserRouter([
  {
    path: "/",
    element: <SignIn />,
    errorElement: <NotFoundPage />,
  },
  {
    path: "/courses",
    element: <CoursesDashboard />,
    errorElement: <NotFoundPage />,
  },
  {
    path: "/courses/detail/:courseId",
    element: <CourseDetail />,
    errorElement: <NotFoundPage />,
  },
]);

const container = document.getElementById("root") as HTMLElement;
const root = createRoot(container);

root.render(<RouterProvider router={router} />);
import { Navigate, Route, Routes } from 'react-router-dom';
import ProtectedRoute from './components/ProtectedRoute';
import CoursePage from './pages/CoursePage';
import DashboardPage from './pages/DashboardPage';
import HomePage from './pages/HomePage';
import LearnHubPage from './pages/LearnHubPage';
import LessonPage from './pages/LessonPage';
import LoginPage from './pages/LoginPage';
import MockInterviewPage from './pages/MockInterviewPage';
import ProgressPage from './pages/ProgressPage';
import ResumeReviewPage from './pages/ResumeReviewPage';
import SignupPage from './pages/SignupPage';
import StudyPlanPage from './pages/StudyPlanPage';
import { isAuthenticated } from './utils/auth';

export default function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<HomePage />} />
      <Route path="/login" element={isAuthenticated() ? <Navigate to="/dashboard" /> : <LoginPage />} />
      <Route path="/signup" element={isAuthenticated() ? <Navigate to="/dashboard" /> : <SignupPage />} />

      <Route element={<ProtectedRoute />}>
        <Route path="/dashboard" element={<DashboardPage />} />
        <Route path="/resume" element={<ResumeReviewPage />} />
        <Route path="/interview" element={<MockInterviewPage />} />
        <Route path="/study-plan" element={<StudyPlanPage />} />
        <Route path="/progress" element={<ProgressPage />} />
        <Route path="/learn-hub" element={<LearnHubPage />} />
        <Route path="/learn-hub/:courseSlug" element={<CoursePage />} />
        <Route path="/learn-hub/:courseSlug/:lessonSlug" element={<LessonPage />} />
      </Route>

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

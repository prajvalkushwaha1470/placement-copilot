import { useEffect, useState } from 'react';
import CourseCard from '../components/CourseCard';
import EmptyState from '../components/EmptyState';
import LoadingSpinner from '../components/LoadingSpinner';
import { courseService } from '../services/courseService';

export default function LearnHubPage() {
  const [courses, setCourses] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    courseService
      .list()
      .then(setCourses)
      .catch(() => setError('Failed to load courses.'))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <LoadingSpinner message="Loading Learn Hub..." />;

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold text-slate-900">Learn Hub</h1>
        <p className="mt-2 text-slate-500">
          Structured courses with interactive examples, exercises, and an AI tutor — learn from
          scratch, not just placement drills.
        </p>
      </div>

      {error && (
        <div className="rounded-xl bg-rose-50 px-4 py-3 text-sm text-rose-600">{error}</div>
      )}

      {courses.length === 0 && !error ? (
        <EmptyState
          title="No courses yet"
          description="Check back soon for new learning content."
        />
      ) : (
        <div className="grid gap-6 sm:grid-cols-2">
          {courses.map((course) => (
            <CourseCard key={course.id} course={course} />
          ))}
        </div>
      )}
    </div>
  );
}

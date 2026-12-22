import { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import LessonProgressBar from '../components/LessonProgressBar';
import LoadingSpinner from '../components/LoadingSpinner';
import { courseService } from '../services/courseService';

const statusLabel = {
  not_started: 'Not started',
  in_progress: 'In progress',
  completed: 'Completed',
};

const statusBadge = {
  not_started: 'bg-slate-100 text-slate-600',
  in_progress: 'bg-amber-50 text-amber-700',
  completed: 'bg-emerald-50 text-emerald-700',
};

export default function CoursePage() {
  const { courseSlug } = useParams();
  const [course, setCourse] = useState(null);
  const [lessonsData, setLessonsData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([courseService.getBySlug(courseSlug), courseService.getLessons(courseSlug)])
      .then(([courseDetail, lessons]) => {
        setCourse(courseDetail);
        setLessonsData(lessons);
      })
      .catch(() => setError('Failed to load course.'))
      .finally(() => setLoading(false));
  }, [courseSlug]);

  if (loading) return <LoadingSpinner message="Loading course..." />;
  if (error || !course) {
    return (
      <div className="rounded-xl bg-rose-50 px-4 py-3 text-sm text-rose-600">
        {error || 'Course not found.'}
      </div>
    );
  }

  return (
    <div className="space-y-8">
      <div>
        <Link to="/learn-hub" className="text-sm text-brand-600 hover:underline">
          ← Back to Learn Hub
        </Link>
        <h1 className="mt-3 text-3xl font-bold text-slate-900">{course.title}</h1>
        <p className="mt-2 text-slate-500">{course.description}</p>
        <div className="mt-4 flex flex-wrap gap-3 text-sm text-slate-500">
          <span className="rounded-full bg-brand-50 px-3 py-1 text-brand-700">{course.category}</span>
          <span className="rounded-full bg-slate-100 px-3 py-1">{course.level}</span>
          <span className="rounded-full bg-slate-100 px-3 py-1">
            ~{course.estimated_hours} hours
          </span>
        </div>
      </div>

      <div className="card">
        <div className="mb-2 flex items-center justify-between">
          <h2 className="font-semibold text-slate-800">Your Progress</h2>
          <span className="text-sm font-medium text-brand-700">{course.progress_percent}%</span>
        </div>
        <LessonProgressBar percent={course.progress_percent} />
        <p className="mt-2 text-sm text-slate-500">
          {course.completed_lessons} of {course.lesson_count} lessons completed
        </p>
      </div>

      <div className="card">
        <h2 className="mb-4 font-semibold text-slate-800">Lessons</h2>
        <div className="space-y-2">
          {lessonsData?.lessons.map((lesson) => (
            <Link
              key={lesson.id}
              to={`/learn-hub/${courseSlug}/${lesson.slug}`}
              className="flex items-center justify-between rounded-xl border border-slate-100 px-4 py-3 transition hover:border-brand-200 hover:bg-brand-50/50"
            >
              <div>
                <p className="font-medium text-slate-800">
                  {lesson.order_index}. {lesson.title}
                </p>
                <p className="mt-0.5 text-sm text-slate-500 line-clamp-1">{lesson.summary}</p>
              </div>
              <div className="ml-4 shrink-0 text-right">
                <span
                  className={`inline-block rounded-full px-2.5 py-0.5 text-xs font-medium ${statusBadge[lesson.status]}`}
                >
                  {statusLabel[lesson.status]}
                </span>
                <p className="mt-1 text-xs text-slate-400">{lesson.estimated_minutes} min</p>
              </div>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
}

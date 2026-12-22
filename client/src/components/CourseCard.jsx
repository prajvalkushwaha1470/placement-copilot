import { Link } from 'react-router-dom';
import LessonProgressBar from './LessonProgressBar';

export default function CourseCard({ course }) {
  return (
    <Link
      to={`/learn-hub/${course.slug}`}
      className="card block transition hover:border-brand-200 hover:shadow-md"
    >
      <div className="flex items-start justify-between gap-4">
        <div>
          <span className="inline-block rounded-full bg-brand-50 px-2.5 py-0.5 text-xs font-medium text-brand-700">
            {course.category}
          </span>
          <h3 className="mt-3 text-lg font-semibold text-slate-900">{course.title}</h3>
          <p className="mt-2 text-sm text-slate-500 line-clamp-2">{course.description}</p>
        </div>
        <span className="shrink-0 rounded-xl bg-slate-100 px-3 py-1 text-xs font-medium text-slate-600">
          {course.level}
        </span>
      </div>

      <div className="mt-4 flex items-center gap-4 text-xs text-slate-500">
        <span>{course.lesson_count} lessons</span>
        <span>~{course.estimated_hours}h</span>
      </div>

      {course.lesson_count > 0 && (
        <div className="mt-4">
          <LessonProgressBar percent={course.progress_percent} />
          <p className="mt-1 text-xs text-slate-500">
            {course.completed_lessons} of {course.lesson_count} completed
          </p>
        </div>
      )}
    </Link>
  );
}

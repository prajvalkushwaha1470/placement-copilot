import { Link, useParams } from 'react-router-dom';

const statusIcon = {
  not_started: '○',
  in_progress: '◐',
  completed: '●',
};

const statusColor = {
  not_started: 'text-slate-400',
  in_progress: 'text-amber-500',
  completed: 'text-emerald-600',
};

export default function LessonSidebar({ lessons, currentLessonId }) {
  const { courseSlug } = useParams();

  return (
    <nav className="card space-y-1 p-3">
      <h3 className="mb-3 px-2 text-xs font-semibold uppercase tracking-wide text-slate-500">
        Lessons
      </h3>
      {lessons.map((lesson) => {
        const active = lesson.id === currentLessonId;
        return (
          <Link
            key={lesson.id}
            to={`/learn-hub/${courseSlug}/${lesson.slug}`}
            className={`flex items-start gap-2 rounded-xl px-2 py-2 text-sm transition ${
              active
                ? 'bg-brand-50 text-brand-700 font-medium'
                : 'text-slate-600 hover:bg-slate-50'
            }`}
          >
            <span className={`mt-0.5 shrink-0 ${statusColor[lesson.status]}`}>
              {statusIcon[lesson.status]}
            </span>
            <span>
              <span className="block">{lesson.title}</span>
              <span className="text-xs text-slate-400">{lesson.estimated_minutes} min</span>
            </span>
          </Link>
        );
      })}
    </nav>
  );
}

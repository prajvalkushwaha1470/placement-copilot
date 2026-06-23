import { useEffect, useState } from 'react';
import DashboardStatCard from '../components/DashboardStatCard';
import EmptyState from '../components/EmptyState';
import LoadingSpinner from '../components/LoadingSpinner';
import { progressService } from '../services/progressService';
import { formatDate, getScoreColor } from '../utils/auth';

export default function ProgressPage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    progressService.getDashboard().then(setData).finally(() => setLoading(false));
  }, []);

  if (loading) return <LoadingSpinner message="Loading progress..." />;
  if (!data) return <EmptyState title="No data" description="Could not load progress data." />;

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold text-slate-900">Progress Tracking</h1>
        <p className="mt-2 text-slate-500">Overview of your placement preparation journey.</p>
      </div>

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {data.stats.map((stat) => (
          <DashboardStatCard key={stat.label} {...stat} />
        ))}
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <div className="card">
          <h2 className="font-semibold text-slate-800">Resume Progress</h2>
          {data.recent_resumes.length === 0 ? (
            <p className="mt-4 text-sm text-slate-500">No resume reviews yet.</p>
          ) : (
            <ul className="mt-4 space-y-3">
              {data.recent_resumes.map((r) => (
                <li
                  key={r.id}
                  className="flex items-center justify-between rounded-xl bg-slate-50 px-4 py-3"
                >
                  <span className="text-sm font-medium text-slate-700">{r.file_name}</span>
                  <span className={`font-bold ${getScoreColor(r.score)}`}>{r.score}/100</span>
                </li>
              ))}
            </ul>
          )}
        </div>

        <div className="card">
          <h2 className="font-semibold text-slate-800">Interview Progress</h2>
          {data.recent_interviews.length === 0 ? (
            <p className="mt-4 text-sm text-slate-500">No interviews completed yet.</p>
          ) : (
            <ul className="mt-4 space-y-3">
              {data.recent_interviews.map((i) => (
                <li
                  key={i.id}
                  className="flex items-center justify-between rounded-xl bg-slate-50 px-4 py-3"
                >
                  <div>
                    <p className="text-sm font-medium text-slate-700">
                      {i.interview_type} — {i.target_role}
                    </p>
                    <p className="text-xs text-slate-400">{formatDate(i.created_at)}</p>
                  </div>
                  <span className={`font-bold ${i.score != null ? getScoreColor(i.score) : 'text-slate-400'}`}>
                    {i.score != null ? `${i.score}/100` : '—'}
                  </span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>

      {data.weak_topics.length > 0 && (
        <div className="card">
          <h2 className="font-semibold text-slate-800">Focus Areas (from latest study plan)</h2>
          <div className="mt-4 flex flex-wrap gap-2">
            {data.weak_topics.map((topic) => (
              <span
                key={topic}
                className="rounded-full bg-amber-100 px-3 py-1 text-sm font-medium text-amber-800"
              >
                {topic}
              </span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import DashboardStatCard from '../components/DashboardStatCard';
import EmptyState from '../components/EmptyState';
import LoadingSpinner from '../components/LoadingSpinner';
import { progressService } from '../services/progressService';
import { formatDate, getScoreColor } from '../utils/auth';

export default function DashboardPage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    progressService
      .getDashboard()
      .then(setData)
      .catch(() => setError('Failed to load dashboard'))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <LoadingSpinner message="Loading dashboard..." />;
  if (error) return <EmptyState title="Error" description={error} />;
  if (!data) return null;

  const { profile } = data;

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold text-slate-900">
          Welcome, {profile.full_name.split(' ')[0]} 👋
        </h1>
        <p className="mt-2 text-slate-500">
          {profile.branch} • {profile.college_name} • Class of {profile.graduation_year}
        </p>
      </div>

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {data.stats.map((stat) => (
          <DashboardStatCard key={stat.label} {...stat} />
        ))}
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <div className="card">
          <h2 className="font-semibold text-slate-800">Quick Actions</h2>
          <div className="mt-4 grid gap-3 sm:grid-cols-2">
            {[
              { to: '/resume', label: 'Review Resume', icon: '📄' },
              { to: '/interview', label: 'Start Interview', icon: '🎤' },
              { to: '/study-plan', label: 'Generate Plan', icon: '📚' },
              { to: '/progress', label: 'View Progress', icon: '📈' },
            ].map((action) => (
              <Link
                key={action.to}
                to={action.to}
                className="flex items-center gap-3 rounded-xl border border-slate-200 p-4 transition hover:border-brand-300 hover:bg-brand-50/50"
              >
                <span className="text-2xl">{action.icon}</span>
                <span className="font-medium text-slate-700">{action.label}</span>
              </Link>
            ))}
          </div>
        </div>

        <div className="card">
          <h2 className="font-semibold text-slate-800">Profile Summary</h2>
          <dl className="mt-4 space-y-3 text-sm">
            <Row label="Email" value={profile.email} />
            <Row label="Target Company" value={profile.target_company || 'Not set'} />
            <Row
              label="Latest Resume Score"
              value={
                data.latest_resume_score != null ? (
                  <span className={`font-bold ${getScoreColor(data.latest_resume_score)}`}>
                    {data.latest_resume_score}/100
                  </span>
                ) : (
                  '—'
                )
              }
            />
            <Row
              label="Weak Topics"
              value={data.weak_topics.length ? data.weak_topics.join(', ') : 'Generate a study plan'}
            />
          </dl>
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <HistorySection
          title="Recent Resume Reviews"
          empty="No resume reviews yet."
          link="/resume"
          items={data.recent_resumes.map((r) => ({
            id: r.id,
            primary: r.file_name,
            secondary: `Score: ${r.score}/100`,
            date: formatDate(r.created_at),
          }))}
        />
        <HistorySection
          title="Recent Interviews"
          empty="No interviews yet."
          link="/interview"
          items={data.recent_interviews.map((i) => ({
            id: i.id,
            primary: `${i.interview_type} — ${i.target_role}`,
            secondary: i.score != null ? `Score: ${i.score}/100` : 'In progress',
            date: formatDate(i.created_at),
          }))}
        />
      </div>
    </div>
  );
}

function Row({ label, value }) {
  return (
    <div className="flex justify-between gap-4">
      <dt className="text-slate-500">{label}</dt>
      <dd className="text-right font-medium text-slate-800">{value}</dd>
    </div>
  );
}

function HistorySection({ title, items, empty, link }) {
  return (
    <div className="card">
      <div className="flex items-center justify-between">
        <h2 className="font-semibold text-slate-800">{title}</h2>
        <Link to={link} className="text-sm font-medium text-brand-600 hover:underline">
          View all
        </Link>
      </div>
      {items.length === 0 ? (
        <p className="mt-4 text-sm text-slate-500">{empty}</p>
      ) : (
        <ul className="mt-4 divide-y divide-slate-100">
          {items.map((item) => (
            <li key={item.id} className="flex items-center justify-between py-3">
              <div>
                <p className="font-medium text-slate-800">{item.primary}</p>
                <p className="text-sm text-slate-500">{item.secondary}</p>
              </div>
              <span className="text-xs text-slate-400">{item.date}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

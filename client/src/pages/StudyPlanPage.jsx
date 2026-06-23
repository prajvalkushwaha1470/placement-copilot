import { useEffect, useState } from 'react';
import EmptyState from '../components/EmptyState';
import LoadingSpinner from '../components/LoadingSpinner';
import StudyPlanCard from '../components/StudyPlanCard';
import { studyPlanService } from '../services/studyPlanService';
import { formatDate } from '../utils/auth';

const INITIAL_FORM = {
  target_company: '',
  target_role: '',
  weak_topics: '',
  hours_per_day: 3,
  duration_weeks: 4,
  skill_level: 'intermediate',
};

export default function StudyPlanPage() {
  const [form, setForm] = useState(INITIAL_FORM);
  const [plan, setPlan] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    studyPlanService.getHistory().then(setHistory).catch(() => {});
  }, [plan]);

  const handleGenerate = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      const weakTopics = form.weak_topics
        .split(',')
        .map((t) => t.trim())
        .filter(Boolean);

      const data = await studyPlanService.generate({
        target_company: form.target_company,
        target_role: form.target_role,
        weak_topics: weakTopics,
        hours_per_day: form.hours_per_day,
        duration_weeks: form.duration_weeks,
        skill_level: form.skill_level,
      });
      setPlan(data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to generate study plan.');
    } finally {
      setLoading(false);
    }
  };

  const loadPlan = async (id) => {
    setLoading(true);
    try {
      const data = await studyPlanService.getById(id);
      setPlan(data);
    } catch {
      setError('Failed to load plan.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold text-slate-900">Study Plan</h1>
        <p className="mt-2 text-slate-500">
          Get a personalized weekly preparation plan tailored to your goals and schedule.
        </p>
      </div>

      <div className="grid gap-8 lg:grid-cols-3">
        <form onSubmit={handleGenerate} className="card space-y-4 lg:col-span-1">
          <h2 className="font-semibold text-slate-800">Plan Settings</h2>

          {[
            ['target_company', 'Target Company'],
            ['target_role', 'Target Role'],
          ].map(([name, label]) => (
            <div key={name}>
              <label htmlFor={name} className="label-text">{label}</label>
              <input
                id={name}
                required
                className="input-field"
                value={form[name]}
                onChange={(e) => setForm({ ...form, [name]: e.target.value })}
              />
            </div>
          ))}

          <div>
            <label htmlFor="weak_topics" className="label-text">
              Weak Topics (comma-separated)
            </label>
            <input
              id="weak_topics"
              className="input-field"
              placeholder="DSA, DBMS, OS, Aptitude"
              value={form.weak_topics}
              onChange={(e) => setForm({ ...form, weak_topics: e.target.value })}
            />
          </div>

          <div>
            <label htmlFor="hours_per_day" className="label-text">Hours per Day</label>
            <input
              id="hours_per_day"
              type="number"
              min={1}
              max={12}
              className="input-field"
              value={form.hours_per_day}
              onChange={(e) => setForm({ ...form, hours_per_day: Number(e.target.value) })}
            />
          </div>

          <div>
            <label htmlFor="duration_weeks" className="label-text">Duration (weeks)</label>
            <input
              id="duration_weeks"
              type="number"
              min={1}
              max={24}
              className="input-field"
              value={form.duration_weeks}
              onChange={(e) => setForm({ ...form, duration_weeks: Number(e.target.value) })}
            />
          </div>

          <div>
            <label htmlFor="skill_level" className="label-text">Skill Level</label>
            <select
              id="skill_level"
              className="input-field"
              value={form.skill_level}
              onChange={(e) => setForm({ ...form, skill_level: e.target.value })}
            >
              <option value="beginner">Beginner</option>
              <option value="intermediate">Intermediate</option>
              <option value="advanced">Advanced</option>
            </select>
          </div>

          {error && (
            <p className="rounded-xl bg-rose-50 px-4 py-3 text-sm text-rose-600">{error}</p>
          )}

          <button type="submit" className="btn-primary w-full" disabled={loading}>
            {loading ? 'Generating...' : 'Generate Study Plan'}
          </button>
        </form>

        <div className="card lg:col-span-1">
          <h2 className="font-semibold text-slate-800">Previous Plans</h2>
          {history.length === 0 ? (
            <p className="mt-4 text-sm text-slate-500">No plans generated yet.</p>
          ) : (
            <ul className="mt-4 divide-y divide-slate-100">
              {history.map((item) => (
                <li key={item.id}>
                  <button
                    type="button"
                    className="w-full py-3 text-left transition hover:text-brand-600"
                    onClick={() => loadPlan(item.id)}
                  >
                    <p className="font-medium text-slate-800">
                      {item.target_role} @ {item.target_company}
                    </p>
                    <p className="text-sm text-slate-500">
                      {item.duration_weeks} weeks • {item.skill_level} • {formatDate(item.created_at)}
                    </p>
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>

        <div className="lg:col-span-1">
          {plan && (
            <div className="card bg-brand-50/50">
              <h2 className="font-semibold text-slate-800">Plan Summary</h2>
              <p className="mt-2 text-sm text-slate-600">{plan.summary}</p>
              <dl className="mt-4 space-y-2 text-sm">
                <div className="flex justify-between">
                  <dt className="text-slate-500">Duration</dt>
                  <dd className="font-medium">{plan.duration_weeks} weeks</dd>
                </div>
                <div className="flex justify-between">
                  <dt className="text-slate-500">Daily Hours</dt>
                  <dd className="font-medium">{plan.hours_per_day}h</dd>
                </div>
              </dl>
            </div>
          )}
        </div>
      </div>

      {loading && <LoadingSpinner message="AI is building your study plan..." />}

      {plan && !loading && (
        <div className="space-y-4">
          <h2 className="text-xl font-semibold text-slate-800">Weekly Timeline</h2>
          {plan.weeks.map((week) => (
            <StudyPlanCard key={week.week} week={week} />
          ))}
        </div>
      )}

      {!plan && !loading && (
        <EmptyState
          title="No study plan yet"
          description="Fill in your goals and click Generate to create a personalized plan."
        />
      )}
    </div>
  );
}

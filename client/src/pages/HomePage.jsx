import { Link } from 'react-router-dom';
import Navbar from '../components/Navbar';

const features = [
  {
    icon: '📄',
    title: 'Resume Review',
    desc: 'AI-powered ATS scoring, strengths analysis, and actionable improvements.',
  },
  {
    icon: '🎤',
    title: 'Mock Interviews',
    desc: 'Practice HR, technical, or mixed interviews with instant AI feedback.',
  },
  {
    icon: '📚',
    title: 'Study Plans',
    desc: 'Personalized weekly plans based on your goals, weak topics, and schedule.',
  },
  {
    icon: '📊',
    title: 'Progress Dashboard',
    desc: 'Track resume scores, interview sessions, and preparation milestones.',
  },
];

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-brand-50 to-white">
      <Navbar />

      <section className="mx-auto max-w-6xl px-6 py-20 text-center">
        <span className="rounded-full bg-brand-100 px-4 py-1.5 text-sm font-medium text-brand-700">
          AI-Powered Placement Prep
        </span>
        <h1 className="mt-6 text-5xl font-bold tracking-tight text-slate-900 md:text-6xl">
          Ace your campus placements with{' '}
          <span className="text-brand-600">Placement Copilot</span>
        </h1>
        <p className="mx-auto mt-6 max-w-2xl text-lg text-slate-600">
          Resume reviews, mock interviews, and personalized study plans — all in one platform
          built for engineering students.
        </p>
        <div className="mt-10 flex flex-wrap items-center justify-center gap-4">
          <Link to="/signup" className="btn-primary px-8 py-3 text-base">
            Get Started Free
          </Link>
          <Link to="/login" className="btn-secondary px-8 py-3 text-base">
            Log in
          </Link>
        </div>
      </section>

      <section className="mx-auto max-w-6xl px-6 pb-24">
        <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
          {features.map((f) => (
            <div key={f.title} className="card text-left transition hover:shadow-md">
              <div className="text-3xl">{f.icon}</div>
              <h3 className="mt-4 font-semibold text-slate-800">{f.title}</h3>
              <p className="mt-2 text-sm text-slate-500">{f.desc}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}

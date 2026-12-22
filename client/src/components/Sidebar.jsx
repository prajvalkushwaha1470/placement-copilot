import { Link, useLocation } from 'react-router-dom';
import { clearAuthData } from '../utils/auth';

const navLinks = [
  { to: '/dashboard', label: 'Dashboard', icon: '📊' },
  { to: '/resume', label: 'Resume Review', icon: '📄' },
  { to: '/interview', label: 'Mock Interview', icon: '🎤' },
  { to: '/study-plan', label: 'Study Plan', icon: '📚' },
  { to: '/learn-hub', label: 'Learn Hub', icon: '🎓' },
  { to: '/progress', label: 'Progress', icon: '📈' },
];

export default function Sidebar() {
  const location = useLocation();

  const handleLogout = () => {
    clearAuthData();
    window.location.href = '/login';
  };

  return (
    <aside className="animate-slide-in-left flex h-full w-64 flex-col border-r border-slate-200 bg-white">
      <div className="border-b border-slate-200 px-6 py-5">
        <Link to="/dashboard" className="flex items-center gap-2">
          <span className="flex h-9 w-9 items-center justify-center rounded-xl bg-brand-600 text-white font-bold">
            PC
          </span>
          <div>
            <p className="font-bold text-slate-900">Placement Copilot</p>
            <p className="text-xs text-slate-500">AI Prep Platform</p>
          </div>
        </Link>
      </div>

      <nav className="flex-1 space-y-1 p-4">
        {navLinks.map((link) => {
          const active = location.pathname.startsWith(link.to);
          return (
            <Link
              key={link.to}
              to={link.to}
              className={`flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm font-medium transition-all duration-200 hover:-translate-y-0.5 active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-500 ${
                active
                  ? 'bg-brand-50 text-brand-700'
                  : 'text-slate-600 hover:bg-slate-50 hover:text-slate-900'
              }`}
            >
              <span>{link.icon}</span>
              {link.label}
            </Link>
          );
        })}
      </nav>

      <div className="border-t border-slate-200 p-4">
        <button
          type="button"
          onClick={handleLogout}
          className="w-full rounded-xl px-3 py-2.5 text-left text-sm font-medium text-slate-600 transition-all duration-200 hover:bg-slate-50 hover:text-slate-900 active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-500"
        >
          Log out
        </button>
      </div>
    </aside>
  );
}

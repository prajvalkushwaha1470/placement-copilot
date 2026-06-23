import { Link } from 'react-router-dom';
import { isAuthenticated } from '../utils/auth';

export default function Navbar() {
  const authed = isAuthenticated();

  return (
    <header className="sticky top-0 z-50 border-b border-slate-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
        <Link to="/" className="flex items-center gap-2">
          <span className="flex h-9 w-9 items-center justify-center rounded-xl bg-brand-600 font-bold text-white">
            PC
          </span>
          <span className="text-lg font-bold text-slate-900">Placement Copilot</span>
        </Link>

        <nav className="flex items-center gap-3">
          {authed ? (
            <Link to="/dashboard" className="btn-primary">
              Go to Dashboard
            </Link>
          ) : (
            <>
              <Link to="/login" className="btn-secondary">
                Log in
              </Link>
              <Link to="/signup" className="btn-primary">
                Sign up
              </Link>
            </>
          )}
        </nav>
      </div>
    </header>
  );
}

import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import Navbar from '../components/Navbar';
import { useAuth } from '../hooks/useAuth';

export default function SignupPage() {
  const navigate = useNavigate();
  const { signup } = useAuth();
  const [form, setForm] = useState({
    full_name: '',
    email: '',
    password: '',
    college_name: '',
    branch: '',
    graduation_year: 2026,
    target_company: '',
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm((prev) => ({
      ...prev,
      [name]: name === 'graduation_year' ? Number(value) : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      await signup({
        ...form,
        target_company: form.target_company || null,
      });
      navigate('/dashboard');
    } catch (err) {
      setError(err.response?.data?.detail || 'Signup failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50">
      <Navbar />
      <div className="mx-auto flex max-w-lg flex-col px-6 py-12">
        <div className="card">
          <h1 className="text-2xl font-bold text-slate-900">Create your account</h1>
          <p className="mt-2 text-sm text-slate-500">Start preparing for placements today.</p>

          <form onSubmit={handleSubmit} className="mt-6 space-y-4">
            {[
              ['full_name', 'Full Name'],
              ['email', 'Email', 'email'],
              ['password', 'Password', 'password'],
              ['college_name', 'College Name'],
              ['branch', 'Branch (e.g. CSE)'],
              ['target_company', 'Target Company (optional)'],
            ].map(([name, label, type = 'text']) => (
              <div key={name}>
                <label htmlFor={name} className="label-text">{label}</label>
                <input
                  id={name}
                  name={name}
                  type={type}
                  required={name !== 'target_company'}
                  className="input-field"
                  value={form[name]}
                  onChange={handleChange}
                />
              </div>
            ))}

            <div>
              <label htmlFor="graduation_year" className="label-text">Graduation Year</label>
              <input
                id="graduation_year"
                name="graduation_year"
                type="number"
                min={2020}
                max={2035}
                required
                className="input-field"
                value={form.graduation_year}
                onChange={handleChange}
              />
            </div>

            {error && (
              <p className="rounded-xl bg-rose-50 px-4 py-3 text-sm text-rose-600">{error}</p>
            )}

            <button type="submit" className="btn-primary w-full" disabled={loading}>
              {loading ? 'Creating account...' : 'Sign up'}
            </button>
          </form>

          <p className="mt-6 text-center text-sm text-slate-500">
            Already have an account?{' '}
            <Link to="/login" className="font-medium text-brand-600 hover:underline">
              Log in
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
}

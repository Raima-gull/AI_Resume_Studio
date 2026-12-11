import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Sparkles, Shield, Zap, CheckCircle2 } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export default function Auth({ mode }) {
  const { login } = useAuth();
  const nav = useNavigate();
  const [form, set] = useState({ name: '', email: '', password: '' });
  const [err, error] = useState('');
  const [busy, loading] = useState(false);

  const submit = async (e) => {
    e.preventDefault();
    loading(true);
    error('');
    try {
      await login(mode === 'register' ? 'register' : 'login', form);
      nav('/app');
    } catch (x) {
      error(x.response?.data?.detail || 'Unable to authenticate');
    } finally {
      loading(false);
    }
  };

  return (
    <div className="auth-page">
      {/* LEFT PANEL — Brand story */}
      <div className="auth-left">
        <Link to="/" className="brand">
          <span className="brand-icon">✦</span> Resume<span>Studio</span>
        </Link>

        <div className="auth-left-content">
          <span className="eyebrow">YOUR NEXT CHAPTER STARTS HERE</span>
          <h1>
            Build a resume that<br />
            <span className="shimmer-text">tells your story.</span>
          </h1>
          <p className="muted">
            Executive-grade templates, AI writing assistance, and ATS analysis —
            all in one refined studio.
          </p>

          <ul className="auth-bullets">
            <li><CheckCircle2 size={18} /> Six professionally designed templates</li>
            <li><CheckCircle2 size={18} /> AI-powered content refinement</li>
            <li><CheckCircle2 size={18} /> ATS keyword analysis and scoring</li>
            <li><CheckCircle2 size={18} /> Instant PDF export, print-ready</li>
          </ul>

          <div className="auth-trust">
            <div className="trust-stars">
              {[...Array(5)].map((_, i) => <span key={i}>★</span>)}
            </div>
            <span>Trusted by 9,000+ professionals worldwide</span>
          </div>
        </div>

        <div className="auth-left-footer">
          <Shield size={14} /> Your data stays private. No invented credentials.
        </div>
      </div>

      {/* RIGHT PANEL — Form */}
      <div className="auth-right">
        <div className="auth-card">
          <div className="auth-card-head">
            <span className="eyebrow">{mode === 'register' ? 'CREATE ACCOUNT' : 'WELCOME BACK'}</span>
            <h2>{mode === 'register' ? 'Get started for free' : 'Sign in to your studio'}</h2>
            <p className="muted">
              {mode === 'register'
                ? 'No credit card required. Start building in under 2 minutes.'
                : 'Your resumes and letters are right where you left them.'}
            </p>
          </div>

          <form onSubmit={submit}>
            {mode === 'register' && (
              <label>
                Full name
                <input
                  required
                  minLength="2"
                  placeholder="Alex Morgan"
                  value={form.name}
                  onChange={(e) => set({ ...form, name: e.target.value })}
                />
              </label>
            )}
            <label>
              Email address
              <input
                type="email"
                required
                placeholder="you@company.com"
                value={form.email}
                onChange={(e) => set({ ...form, email: e.target.value })}
              />
            </label>
            <label>
              Password
              <input
                type="password"
                minLength="8"
                required
                placeholder="At least 8 characters"
                value={form.password}
                onChange={(e) => set({ ...form, password: e.target.value })}
              />
            </label>
            {err && <p className="error">{err}</p>}
            <button className="btn full" disabled={busy}>
              {busy ? 'Please wait…' : mode === 'register' ? 'Create my account' : 'Sign in'}
              <Sparkles size={16} />
            </button>
          </form>

          <div className="auth-divider"><span>or</span></div>

          <p className="auth-switch">
            {mode === 'register' ? 'Already have an account?' : 'New to Resume Studio?'}{' '}
            <Link to={mode === 'register' ? '/login' : '/register'}>
              {mode === 'register' ? 'Sign in' : 'Create account'}
            </Link>
          </p>
        </div>
      </div>

      {/* Decorative character */}
      <div className="auth-character">
        <div className="auth-face">
          <div className="eye"></div>
          <div className="eye"></div>
          <div className="smile"></div>
        </div>
        <div className="auth-hand"></div>
      </div>
    </div>
  );
}
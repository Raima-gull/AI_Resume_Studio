import { useEffect, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { Sparkles, Save, FileEdit, Loader2 } from 'lucide-react';
import API from '../services/api';
import ResumeForm from '../components/ResumeForm';

export default function Editor() {
  const { id } = useParams();
  const nav = useNavigate();
  const [item, setItem] = useState(null);
  const [loading, setLoading] = useState(!!id);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!id) return;

    setLoading(true);
    setError('');

    API.get(`/resumes/${id}`)
      .then((r) => setItem(r.data))
      .catch((e) => {
        setError(e.response?.data?.detail || 'Could not load resume.');
        setTimeout(() => nav('/app/resumes'), 3000);
      })
      .finally(() => setLoading(false));
  }, [id, nav]);

  if (id && loading) {
    return (
      <div className="center" style={{ minHeight: '60vh', display: 'flex', flexDirection: 'column', gap: '16px' }}>
        <Loader2 size={32} className="spin" style={{ color: 'var(--primary)' }} />
        <p style={{ fontWeight: '600' }}>Loading your resume…</p>
      </div>
    );
  }

  if (id && error) {
    return (
      <div className="center" style={{ minHeight: '60vh', display: 'flex', flexDirection: 'column', gap: '12px' }}>
        <p className="error" style={{ fontSize: '16px' }}>{error}</p>
        <p className="muted">Redirecting to your library…</p>
      </div>
    );
  }

  return (
    <>
      <div className="editor-hero">
        <div className="editor-hero-left">
          <div className="writer-character">
            <div className="writer-hand"><div className="pen"></div></div>
            <div className="writer-paper">
              <div className="writing-line"></div>
              <div className="writing-line"></div>
              <div className="writing-line short"></div>
            </div>
          </div>
          <div>
            <span className="eyebrow">{id ? 'EDIT YOUR DOCUMENT' : 'START FRESH'}</span>
            <h1>{id ? 'Refine your resume' : 'Create a resume'}</h1>
            <p className="muted">Add your real experience and make every detail count.</p>
          </div>
        </div>
        <div className="editor-hero-badges">
          <span className="editor-badge"><FileEdit size={13} /> Live editable</span>
          <span className="editor-badge"><Sparkles size={13} /> AI-assisted</span>
          <span className="editor-badge"><Save size={13} /> Auto-saves</span>
        </div>
      </div>

      <ResumeForm
        initial={item}
        onSaved={(x) => {
          if (!id) nav(`/app/editor/${x.id}`, { replace: true });
        }}
      />
    </>
  );
}
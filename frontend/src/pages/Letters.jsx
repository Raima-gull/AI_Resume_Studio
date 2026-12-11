import { useEffect, useState } from 'react';
import {
  Sparkles, Download, Copy, Mail, Briefcase, Building2,
  ArrowRight, Send, CheckCircle2, FileText
} from 'lucide-react';
import API from '../services/api';

export default function Letters() {
  const [form, set] = useState({ job_title: '', company_name: '', job_description: '', experience: '' });
  const [items, update] = useState([]);
  const [busy, loading] = useState(false);
  const [error, err] = useState('');
  const [draft, draftSet] = useState('');

  useEffect(() => {
    API.get('/cover-letters').then(r => update(r.data)).catch(() => {});
  }, []);

  const gen = async (e) => {
    e.preventDefault();
    loading(true); err('');
    try {
      const r = await API.post('/cover-letters/generate', form);
      draftSet(r.data.content);
      update(x => [{
        id: r.data.id,
        job_title: form.job_title,
        company_name: form.company_name,
        content: r.data.content
      }, ...x]);
    } catch (e) {
      err(e.response?.data?.detail || 'Could not generate letter');
    } finally {
      loading(false);
    }
  };

  // FIXED: Copy function with fallback for all browsers
  const handleCopy = async () => {
    if (!draft) return;
    try {
      await navigator.clipboard.writeText(draft);
      alert('Cover letter copied to clipboard!');
    } catch (err) {
      const textArea = document.createElement("textarea");
      textArea.value = draft;
      textArea.style.position = "absolute";
      textArea.style.left = "-999999px";
      document.body.appendChild(textArea);
      textArea.select();
      try {
        document.execCommand('copy');
        alert('Cover letter copied to clipboard!');
      } catch (e) {
        alert('Failed to copy text. Please select and copy manually.');
      }
      textArea.remove();
    }
  };

  // FIXED: PDF download for all browsers
  const pdf = async () => {
    try {
      const r = await API.post('/pdf/cover-letter', { content: draft }, { responseType: 'blob' });
      const u = URL.createObjectURL(r.data);
      const a = document.createElement('a');
      a.href = u; 
      a.download = 'cover-letter.pdf'; 
      document.body.appendChild(a); // Required for Firefox/Safari
      a.click();
      a.remove();
      URL.revokeObjectURL(u);
    } catch (err) {
      alert('Could not download PDF. Please try again.');
    }
  };

  return (
    <>
      {/* HERO */}
      <section className="mini-hero">
        <div className="mini-hero-bg"></div>
        <div className="mini-hero-left">
          <span className="eyebrow">APPLICATION WRITING</span>
          <h1>Make your <span className="shimmer-text">first impression</span> count.</h1>
          <p className="muted">Craft a tailored cover letter that speaks directly to the role — in your voice.</p>
          <div className="mini-hero-pills">
            <span><Sparkles size={12} /> AI-crafted</span>
            <span><CheckCircle2 size={12} /> Role-aware</span>
            <span><Download size={12} /> PDF ready</span>
          </div>
        </div>
        <div className="mini-hero-icon">
          <Mail size={44} />
        </div>
      </section>

      {/* FORM */}
      <form className="panel tool-panel letters-form" onSubmit={gen}>
        <div className="form-grid">
          <label>
            <span style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
              <Briefcase size={14} style={{ color: 'var(--accent)' }} /> Job title
            </span>
            <input
              required
              value={form.job_title}
              placeholder="e.g. Senior Product Designer"
              onChange={e => set({ ...form, job_title: e.target.value })}
            />
          </label>
          <label>
            <span style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
              <Building2 size={14} style={{ color: 'var(--accent)' }} /> Company name
            </span>
            <input
              required
              value={form.company_name}
              placeholder="e.g. Stripe"
              onChange={e => set({ ...form, company_name: e.target.value })}
            />
          </label>
        </div>

        <label>
          Job description
          <textarea
            rows="5"
            value={form.job_description}
            placeholder="Paste the role description to align your letter with their needs…"
            onChange={e => set({ ...form, job_description: e.target.value })}
          />
        </label>

        <label>
          Your relevant experience
          <textarea
            rows="5"
            value={form.experience}
            placeholder="Summarize what makes you a strong fit — wins, skills, values…"
            onChange={e => set({ ...form, experience: e.target.value })}
          />
        </label>

        <button className="btn letters-gen-btn" disabled={busy}>
          <Sparkles size={16} />
          {busy ? 'Generating…' : 'Generate cover letter'}
        </button>

        {error && <p className="error">{error}</p>}

        {draft && (
          <div className="letters-draft">
            <div className="letters-draft-head">
              <div>
                <span className="eyebrow">YOUR LETTER</span>
                <h3>Edit and download</h3>
              </div>
              <div style={{ display: 'flex', gap: 6 }}>
                <button
                  type="button"
                  className="text-btn"
                  onClick={handleCopy}
                >
                  <Copy size={15} /> Copy
                </button>
                <button type="button" className="text-btn" onClick={pdf}>
                  <Download size={15} /> PDF
                </button>
              </div>
            </div>
            <textarea
              className="letters-textarea"
              rows="16"
              value={draft}
              onChange={e => draftSet(e.target.value)}
            />
          </div>
        )}
      </form>

      {/* SAVED LETTERS */}
      <div className="panel letters-library">
        <div className="panel-heading">
          <div>
            <span className="eyebrow">YOUR LIBRARY</span>
            <h2 style={{ fontSize: 20, margin: '4px 0 0' }}>Saved letters</h2>
          </div>
          <span className="letters-count">
            {items.length} draft{items.length !== 1 ? 's' : ''}
          </span>
        </div>

        {items.length === 0 ? (
          <div className="empty-state" style={{ padding: 40 }}>
            <div style={{ margin: '0 auto 16px', width: 64, height: 64, borderRadius: 16, background: 'var(--primary-light)', color: 'var(--primary)', display: 'grid', placeItems: 'center' }}>
              <Mail size={26} />
            </div>
            <h3 style={{ fontSize: 16, marginBottom: 6 }}>No letters yet</h3>
            <p style={{ fontSize: 13, color: 'var(--text-muted)', margin: 0 }}>
              Generated cover letters will appear here.
            </p>
          </div>
        ) : (
          <div className="letters-list">
            {items.map(x => (
              <button className="letters-row" key={x.id} onClick={() => draftSet(x.content)}>
                <div className="doc-icon"><Mail size={16} /></div>
                <div className="letters-row-body">
                  <b>{x.job_title}</b>
                  <small>{x.company_name}</small>
                </div>
                <span className="letters-row-open">Open <ArrowRight size={13} /></span>
              </button>
            ))}
          </div>
        )}
      </div>
    </>
  );
}
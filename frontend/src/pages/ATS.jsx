import { useState } from 'react';
import {
  Upload, ScanSearch, CheckCircle2, AlertCircle, TrendingUp,
  FileCheck, Sparkles, X, Target, Award, ShieldCheck, BarChart3, Zap
} from 'lucide-react';
import API from '../services/api';

export default function ATS() {
  const [file, setFile] = useState(null);
  const [jd, setJd] = useState('');
  const [result, setResult] = useState(null);
  const [busy, loading] = useState(false);
  const [error, err] = useState('');

  const run = async (e) => {
    e.preventDefault();
    if (!file) return;
    loading(true); err(''); setResult(null);
    const fd = new FormData();
    fd.append('file', file);
    fd.append('job_description', jd);
    try {
      const r = await API.post('/ats/analyze', fd);
      setResult(r.data);
    } catch (x) {
      err(x.response?.data?.detail || 'Analysis failed. Please check your PDF and try again.');
    } finally {
      loading(false);
    }
  };

  const scoreTier = result
    ? result.score >= 80 ? { label: 'Excellent', color: '#059669', bg: '#ecfdf5' }
      : result.score >= 60 ? { label: 'Good', color: '#d97706', bg: '#fef3c7' }
      : { label: 'Needs Work', color: '#dc2626', bg: '#fef2f2' }
    : null;

  return (
    <>
      {/* HERO */}
      <section className="mini-hero">
        <div className="mini-hero-bg"></div>
        <div className="mini-hero-left">
          <span className="eyebrow">RESUME INTELLIGENCE</span>
          <h1>Know what your resume <span className="shimmer-text">communicates.</span></h1>
          <p className="muted">Review structure, readability, and job-description keywords — instantly.</p>
          <div className="mini-hero-pills">
            <span><ShieldCheck size={12} /> ATS-tested</span>
            <span><Zap size={12} /> Instant results</span>
            <span><Target size={12} /> Keyword-aware</span>
          </div>
        </div>
        <div className="mini-hero-icon">
          <ScanSearch size={44} />
        </div>
      </section>

      {/* FORM */}
      <form className="panel tool-panel ats-form" onSubmit={run}>
        <label className={`upload-zone ${file ? 'has-file' : ''}`}>
          {file ? (
            <>
              <FileCheck size={26} />
              <b>{file.name}</b>
              <span>{(file.size / 1024).toFixed(1)} KB · ready</span>
              <button
                type="button"
                className="text-btn"
                onClick={(e) => { e.preventDefault(); setFile(null); }}
              >
                <X size={14} /> Remove
              </button>
            </>
          ) : (
            <>
              <Upload size={26} />
              <b>Upload your resume PDF</b>
              <span>Text-based PDF · Maximum 8 MB</span>
            </>
          )}
          <input
            type="file"
            accept="application/pdf"
            onChange={(e) => setFile(e.target.files[0])}
            style={{ display: 'none' }}
          />
        </label>

        <label>
          <span style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
            <Target size={14} style={{ color: 'var(--accent)' }} />
            Paste the job description
            <span className="muted" style={{ marginLeft: 'auto', fontWeight: 400 }}>optional</span>
          </span>
          <textarea
            rows="6"
            value={jd}
            onChange={(e) => setJd(e.target.value)}
            placeholder="Add the job description to compare relevant keywords…"
          />
        </label>

        <button className="btn ats-run-btn" disabled={!file || busy}>
          <ScanSearch size={16} />
          {busy ? 'Analyzing…' : 'Analyze resume'}
        </button>

        {error && <p className="error">{error}</p>}
      </form>

      {/* RESULTS */}
      {result && (
        <div className="ats-results">
          <div className="panel ats-score-panel">
            <div className="ats-score-wrap">
              <div className="ats-score-badge" style={{ background: scoreTier.bg, color: scoreTier.color }}>
                <b>{result.score}</b>
                <small>/100</small>
              </div>
              <div>
                <span className="ats-tier-badge" style={{ background: scoreTier.bg, color: scoreTier.color }}>
                  <Award size={12} /> {scoreTier.label}
                </span>
                <h2 style={{ fontSize: 22, margin: '8px 0 6px' }}>Your resume review</h2>
                <p className="muted" style={{ margin: 0, fontSize: 13 }}>
                  Estimated ATS compatibility based on structure, readability, and keyword coverage.
                </p>
              </div>
            </div>

            <div className="ats-metrics">
              <div className="ats-metric">
                <div className="ats-metric-icon" style={{ background: '#e6f2ec', color: '#0f5132' }}>
                  <TrendingUp size={18} />
                </div>
                <div>
                  <small>Keyword match</small>
                  <b>{result.keyword_match === null ? '—' : `${result.keyword_match}%`}</b>
                </div>
              </div>
              <div className="ats-metric">
                <div className="ats-metric-icon" style={{ background: '#faf3e0', color: '#b8860b' }}>
                  <BarChart3 size={18} />
                </div>
                <div>
                  <small>Readability</small>
                  <b>{result.readability_score}/100</b>
                </div>
              </div>
              <div className="ats-metric">
                <div className="ats-metric-icon" style={{ background: '#fee2e2', color: '#b91c1c' }}>
                  <AlertCircle size={18} />
                </div>
                <div>
                  <small>Missing sections</small>
                  <b>{result.missing_sections.length}</b>
                </div>
              </div>
            </div>
          </div>

          <div className="panel ats-block">
            <h3 className="ats-block-title">
              <Sparkles size={16} /> Recommendations
            </h3>
            <div className="ats-rec-list">
              {result.recommendations.map((x, i) => (
                <div className="ats-rec" key={i}>
                  <AlertCircle size={15} />
                  <p>{x}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="panel ats-block">
            <h3 className="ats-block-title">
              <ShieldCheck size={16} /> Detected sections
            </h3>
            <div className="ats-sections">
              {Object.entries(result.section_analysis).map(([k, v]) => (
                <div className={`ats-section ${v ? 'good' : 'bad'}`} key={k}>
                  {v ? <CheckCircle2 size={14} /> : <AlertCircle size={14} />}
                  <span>{k}</span>
                  <small>{v ? 'Found' : 'Missing'}</small>
                </div>
              ))}
            </div>
          </div>

          {result.missing_keywords?.length > 0 && (
            <div className="panel ats-block">
              <h3 className="ats-block-title">
                <Target size={16} /> Suggested keywords to add
              </h3>
              <p className="muted" style={{ marginBottom: 14, marginTop: 0, fontSize: 13 }}>
                These keywords appear in the job description but not clearly in your resume.
              </p>
              <div className="ats-keywords">
                {result.missing_keywords.map((x, i) => (
                  <span key={i}>{x}</span>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </>
  );
}


import { useRef, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Sparkles, Upload, FileText, X, Loader2, Save, Download, PencilLine, CheckCircle2, Wand2, Bot, ArrowRight,
} from 'lucide-react';

import API from '../services/api';
import ResumePreview from '../components/ResumePreview';

const templates = [
  ['modern', 'Modern Professional'],
  ['minimal', 'Minimal Clean'],
  ['corporate', 'Corporate Executive'],
  ['creative', 'Creative Designer'],
  ['technical', 'Technical Developer'],
  ['elegant', 'Elegant Professional'],
];

const accents = {
  modern: '#0f5132',
  minimal: '#334155',
  corporate: '#1e3a5f',
  creative: '#b45378',
  technical: '#256080',
  elegant: '#9a7445',
};

const actions = [
  { id: 'full_resume', label: 'Complete Resume', icon: FileText, hint: 'A designed visual CV' },
  { id: 'summary', label: 'Professional Summary', icon: Sparkles, hint: 'A polished intro paragraph' },
  { id: 'experience', label: 'Improve Experience', icon: Wand2, hint: 'Sharper achievement bullets' },
  { id: 'skills', label: 'Organize Skills', icon: Bot, hint: 'Grouped, recruiter-friendly' },
  { id: 'cover_letter', label: 'Cover Letter', icon: FileText, hint: 'Tailored to a role' },
];

export default function AI() {
  const navigate = useNavigate();

  const [action, setAction] = useState('full_resume');
  const [content, setContent] = useState('');
  const [file, setFile] = useState(null);

  const [resume, setResume] = useState(null);
  const [template, setTemplate] = useState('modern');
  const [savedId, setSavedId] = useState('');

  const [busy, setBusy] = useState(false);
  const [saving, setSaving] = useState(false);

  const [error, setError] = useState('');
  const [message, setMessage] = useState('');

  const fileInputRef = useRef(null);

  const handleFile = (event) => {
    const selected = event.target.files?.[0];
    if (!selected) return;

    const extension = selected.name.split('.').pop().toLowerCase();
    if (!['pdf', 'docx', 'txt'].includes(extension)) {
      setError('Only PDF, DOCX and TXT files are supported.');
      event.target.value = '';
      return;
    }
    if (selected.size > 10 * 1024 * 1024) {
      setError('File size must be under 10 MB.');
      event.target.value = '';
      return;
    }
    setFile(selected);
    setError('');
    setResume(null);
    setSavedId('');
  };

  const removeFile = () => {
    setFile(null);
    setResume(null);
    setSavedId('');
    if (fileInputRef.current) fileInputRef.current.value = '';
  };

  const run = async () => {
    if (!content.trim() && !file) {
      setError('Please enter your details or upload an existing CV.');
      return;
    }
    setBusy(true);
    setError('');
    setMessage('');
    setResume(null);
    setSavedId('');

    try {
      let response;
      if (file) {
        const formData = new FormData();
        formData.append('file', file);
        formData.append('action', action);
        formData.append('context', content);
        response = await API.post('/ai/generate-from-cv', formData);
      } else {
        response = await API.post('/ai/generate', { action, content, context: {} });
      }

      if (action === 'full_resume') {
        if (!response.data.resume || typeof response.data.resume !== 'object') {
          throw new Error('Backend ne structured CV data return nahi ki.');
        }
        setResume(response.data.resume);
      } else {
        setMessage(response.data.content || 'No content generated.');
      }
    } catch (err) {
      console.error('AI Generation Error:', err);
      setError(err.response?.data?.detail || err.message || 'AI generation failed.');
    } finally {
      setBusy(false);
    }
  };

  const saveResume = async (openEditor = false) => {
    if (!resume) return;
    setSaving(true);
    setError('');
    try {
      const name = resume.personal?.full_name?.trim() || 'My Professional Resume';
      const payload = {
        title: `${name} - Resume`,
        template,
        accent_color: accents[template] || accents.modern,
        data: resume,
      };

      let response;
      if (savedId) {
        response = await API.put(`/resumes/${savedId}`, payload);
      } else {
        response = await API.post('/resumes', payload);
        setSavedId(response.data.id);
      }
      setMessage('CV saved successfully.');
      if (openEditor) navigate(`/app/editor/${response.data.id}`);
      return response.data.id;
    } catch (err) {
      setError(err.response?.data?.detail || 'Could not save your CV.');
      return null;
    } finally {
      setSaving(false);
    }
  };

  // ✅ BACKEND SE PDF DOWNLOAD (ReportLab se perfect design)
  const downloadPdf = async () => {
    let id = savedId;
    if (!id) id = await saveResume(false);
    if (!id) return;

    setSaving(true);
    try {
      const response = await API.get(`/pdf/resume/${id}`, { responseType: 'blob' });
      const url = URL.createObjectURL(response.data);
      const anchor = document.createElement('a');
      anchor.href = url;
      anchor.download = `${resume.personal?.full_name || 'resume'}.pdf`;
      document.body.appendChild(anchor);
      anchor.click();
      anchor.remove();
      URL.revokeObjectURL(url);
      setMessage('PDF downloaded successfully.');
    } catch (err) {
      setError(err.response?.data?.detail || 'Could not download PDF.');
    } finally {
      setSaving(false);
    }
  };

  return (
    <>
      <div className="ai-hero">
        <div className="ai-hero-left">
          <span className="eyebrow">AI RESUME STUDIO</span>
          <h1>Describe yourself.<br /><span className="shimmer-text">We'll craft the CV.</span></h1>
          <p className="muted">Share your background in plain words — or upload an existing CV.</p>
          <div className="ai-steps">
            <div className="ai-step done"><span>1</span> Describe</div>
            <div className="ai-step-line"></div>
            <div className="ai-step active"><span>2</span> Generate</div>
            <div className="ai-step-line"></div>
            <div className="ai-step"><span>3</span> Save & Export</div>
          </div>
        </div>

        <div className="ai-hero-visual">
          <div className={`ai-robot ${busy ? 'thinking' : ''}`}>
            <div className="robot-head">
              <div className="robot-eye"></div>
              <div className="robot-eye"></div>
              <div className="robot-antenna"></div>
            </div>
            <div className="robot-body"></div>
          </div>
          <span className="status-chip">✦ Local AI · Private</span>
        </div>
      </div>

      <div className="ai-action-tabs">
        {actions.map(({ id, label, icon: Icon, hint }) => (
          <button
            key={id}
            type="button"
            className={`ai-action-tab ${action === id ? 'active' : ''}`}
            onClick={() => !busy && setAction(id)}
            disabled={busy}
          >
            <div className="ai-tab-icon"><Icon size={18} /></div>
            <div>
              <b>{label}</b>
              <small>{hint}</small>
            </div>
            {action === id && <CheckCircle2 size={16} className="ai-tab-check" />}
          </button>
        ))}
      </div>

      <div className="panel tool-panel ai-builder-panel">
        <label>
          Tell AI about yourself
          <span className="muted">Your personal details, education, skills, projects</span>
          <textarea
            rows="12"
            value={content}
            disabled={busy}
            onChange={(event) => {
              setContent(event.target.value);
              setError('');
            }}
            placeholder={`Example:\n\nMy name is Sarah Ahmed...`}
          />
        </label>

        <div className="upload-section">
          <label>Upload existing CV <span className="muted">(Optional — PDF, DOCX or TXT)</span></label>
          <div className="upload-zone">
            {file ? (
              <>
                <FileText size={30} />
                <b>{file.name}</b>
                <button type="button" className="text-btn" onClick={removeFile} disabled={busy}>
                  <X size={15} /> Remove file
                </button>
              </>
            ) : (
              <>
                <Upload size={30} />
                <b>Upload your old CV (optional)</b>
                <button type="button" className="text-btn" onClick={() => fileInputRef.current?.click()} disabled={busy}>
                  Choose File
                </button>
                <input ref={fileInputRef} type="file" accept=".pdf,.docx,.txt" onChange={handleFile} style={{ display: 'none' }} />
              </>
            )}
          </div>
        </div>

        <button type="button" className="btn ai-generate-btn" disabled={busy || (!content.trim() && !file)} onClick={run}>
          {busy ? <><Loader2 size={17} className="spin" /> Generating your CV…</> : <><Sparkles size={17} /> Generate with AI <ArrowRight size={15} /></>}
        </button>

        {error && <p className="error">{error}</p>}
        {message && !resume && (
          <div className="result-box">
            <h3>Generated Content</h3>
            <textarea rows="12" readOnly value={message} />
          </div>
        )}
      </div>

      {resume && (
        <section className="ai-generated-section">
          <div className="ai-result-heading">
            <div>
              <span className="eyebrow">YOUR GENERATED CV</span>
              <h2>Choose a design and preview</h2>
              <p className="muted">This is the actual CV layout. Save it to edit all fields or download its PDF.</p>
            </div>

            <label className="template-picker">
              CV Template
              <select value={template} onChange={(e) => setTemplate(e.target.value)}>
                {templates.map(([id, label]) => (
                  <option value={id} key={id}>{label}</option>
                ))}
              </select>
            </label>
          </div>

          <div className="ai-cv-preview-wrap">
            <ResumePreview
              data={resume}
              template={template}
              accent={accents[template] || accents.modern}
            />
          </div>

          <div className="ai-cv-actions">
            <button className="btn" onClick={() => saveResume(false)} disabled={saving}>
              <Save size={16} /> {saving ? 'Saving…' : savedId ? 'Save Changes' : 'Save CV'}
            </button>
            <button className="btn btn-secondary" onClick={() => saveResume(true)} disabled={saving}>
              <PencilLine size={16} /> Save &amp; Edit CV
            </button>
            <button className="btn btn-secondary" onClick={downloadPdf} disabled={saving}>
              <Download size={16} /> {saving ? 'Preparing…' : 'Download PDF'}
            </button>
          </div>

          {message && <p className="notice">{message}</p>}
        </section>
      )}
    </>
  );
}
import { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import { Plus, Trash2, Sparkles, Save, Download, Loader2 } from 'lucide-react';
import API from '../services/api';
import ResumePreview from './ResumePreview';

// ✅ Khali form ke liye (Alex Morgan hata diya)
const emptyData = {
  personal: {
    full_name: '',
    professional_title: '',
    email: '',
    phone: '',
    address: '',
    linkedin: '',
    github: '',
    portfolio: ''
  },
  summary: '',
  experience: [],
  education: [],
  skills: [],
  projects: [],
  certifications: [],
  achievements: [],
  languages: [],
  volunteer: [],
  publications: [],
  interests: []
};

const templateAccents = {
  modern: '#6e1736',
  minimal: '#334155',
  corporate: '#1e3a5f',
  creative: '#b45378',
  technical: '#256080',
  elegant: '#9a7445'
};

const getResumeId = (result) => {
  const candidates = [
    result?.id, result?._id, result?.resume_id,
    result?.data?.id, result?.data?._id, result?.data?.resume_id,
    result?.resume?.id, result?.resume?._id, result?.resume?.resume_id
  ];
  const id = candidates.find(v => v !== undefined && v !== null && String(v).trim() !== '');
  return id ? String(id) : null;
};

const makeSafeFileName = (value) => {
  const safe = String(value || 'resume')
    .replace(/[<>:"/\\|?*\u0000-\u001F]/g, '')
    .trim()
    .replace(/\s+/g, '-');
  return `${safe || 'resume'}.pdf`;
};

export default function ResumeForm({ initial, onSaved }) {
  const [searchParams] = useSearchParams();
  const urlTemplate = searchParams.get('template') || 'modern';

  const [data, setData] = useState(initial?.data || emptyData);
  const [title, setTitle] = useState(initial?.title || 'My Professional Resume');
  const [template, setTemplate] = useState(initial?.template || urlTemplate);
  const [busy, setBusy] = useState(false);
  const [pdfBusy, setPdfBusy] = useState(false);
  const [msg, setMsg] = useState('');

  const [savedResumeId, setSavedResumeId] = useState(getResumeId(initial));

  useEffect(() => {
    if (!initial) setTemplate(urlTemplate);
  }, [urlTemplate, initial]);

  useEffect(() => {
    const incomingId = getResumeId(initial);
    if (incomingId) setSavedResumeId(incomingId);
  }, [initial]);

  const set = (path, value) => {
    setData((current) => {
      const next = structuredClone(current);
      let target = next;
      for (let i = 0; i < path.length - 1; i += 1) {
        const key = path[i];
        const nextKey = path[i + 1];
        if (target[key] == null) {
          target[key] = typeof nextKey === 'number' ? [] : {};
        }
        target = target[key];
      }
      target[path[path.length - 1]] = value;
      return next;
    });
  };

  const add = (key) => {
    setData((current) => ({
      ...current,
      [key]: [...(current[key] || []), key === 'skills' ? '' : {}]
    }));
  };

  const update = (key, index, field, value) => {
    setData((current) => ({
      ...current,
      [key]: (current[key] || []).map((item, itemIndex) =>
        itemIndex === index ? { ...item, [field]: value } : item
      )
    }));
  };

  const remove = (key, index) => {
    setData((current) => ({
      ...current,
      [key]: (current[key] || []).filter((_, itemIndex) => itemIndex !== index)
    }));
  };

  const saveResume = async ({ showMessage = true } = {}) => {
    const payload = {
      title,
      template,
      accent_color: templateAccents[template] || templateAccents.modern,
      data
    };

    const currentId = savedResumeId || getResumeId(initial);

    try {
      const response = currentId
        ? await API.put(`/resumes/${currentId}`, payload)
        : await API.post('/resumes', payload);

      const returnedId = getResumeId(response?.data);
      const resumeId = returnedId || currentId;

      if (resumeId) setSavedResumeId(resumeId);
      onSaved?.(response.data);
      if (showMessage) setMsg('Resume saved successfully.');
      return resumeId;
    } catch (error) {
      setMsg(error.response?.data?.detail || 'Could not save resume.');
      return null;
    }
  };

  const save = async () => {
    setBusy(true);
    setMsg('');
    try {
      const resumeId = await saveResume();
      if (!resumeId) setMsg('Resume saved, but the server did not return its ID.');
    } catch (error) {
      setMsg(error.response?.data?.detail || 'Could not save resume. Please try again.');
    } finally {
      setBusy(false);
    }
  };

  const downloadPDF = async () => {
    if (pdfBusy || busy) return;
    setPdfBusy(true);
    setMsg('');

    try {
      const resumeId = await saveResume({ showMessage: false });
      if (!resumeId) throw new Error('Resume ID not found. Please save the resume first.');

      setMsg('Generating PDF…');
      const response = await API.get(`/pdf/resume/${resumeId}`, { responseType: 'blob' });

      if (response.data.type === 'application/json') {
        const text = await response.data.text();
        const errorData = JSON.parse(text);
        throw new Error(errorData.detail || 'Could not generate PDF.');
      }

      const pdfBlob = new Blob([response.data], { type: 'application/pdf' });
      const objectUrl = window.URL.createObjectURL(pdfBlob);
      const link = document.createElement('a');

      link.href = objectUrl;
      link.download = makeSafeFileName(title);
      document.body.appendChild(link);
      link.click();
      link.remove();

      window.setTimeout(() => window.URL.revokeObjectURL(objectUrl), 1000);
      setMsg('PDF downloaded successfully.');
    } catch (error) {
      setMsg(error.response?.data?.detail || error.message || 'Could not download PDF.');
    } finally {
      setPdfBusy(false);
    }
  };

  const ai = async (action, key) => {
    setBusy(true);
    setMsg('');
    try {
      const response = await API.post('/ai/generate', {
        action,
        content: typeof data[key] === 'string' ? data[key] : JSON.stringify(data[key]),
        context: { personal: data.personal }
      });
      if (key === 'summary') {
        set('summary', response.data.content);
        setMsg('Professional summary generated.');
      } else {
        setMsg(response.data.content);
      }
    } catch (error) {
      setMsg(error.response?.data?.detail || 'AI service unavailable.');
    } finally {
      setBusy(false);
    }
  };

  const fields = (object, path) =>
    Object.entries(object).map(([key, value]) => (
      <label key={key}>
        {key.replaceAll('_', ' ')}
        <input
          value={value || ''}
          onChange={(event) => set([...path, key], event.target.value)}
          placeholder={key.replaceAll('_', ' ')}
        />
      </label>
    ));

  const groups = [
    ['experience', 'Work Experience', ['job_title', 'company', 'employment_type', 'start_date', 'end_date', 'description', 'responsibilities', 'achievements']],
    ['education', 'Education', ['degree', 'institute', 'start_date', 'end_date', 'description']],
    ['projects', 'Projects', ['name', 'description', 'technologies', 'link']],
    ['certifications', 'Certifications', ['title', 'organization', 'issue_date']],
    ['achievements', 'Achievements', ['title', 'description']],
    ['languages', 'Languages', ['name', 'level']],
    ['volunteer', 'Volunteer Experience', ['title', 'organization', 'description']],
    ['publications', 'Publications', ['title', 'description']],
    ['interests', 'Interests', ['name']]
  ];

  return (
    <div className="editor-grid">
      <section className="panel editor-panel">
        <div className="panel-heading">
          <div>
            <span className="eyebrow">RESUME BUILDER</span>
            <h2>Build your story</h2>
          </div>
          <div className="flex items-center gap-2">
            <button type="button" className="btn" onClick={save} disabled={busy || pdfBusy}>
              <Save size={16} /> {busy ? 'Saving…' : 'Save resume'}
            </button>
            <button type="button" className="btn" onClick={downloadPDF} disabled={pdfBusy || busy}>
              {pdfBusy ? <><Loader2 size={16} className="spin" /> Preparing…</> : <><Download size={16} /> Download PDF</>}
            </button>
          </div>
        </div>

        <div className="form-grid">
          <label>Resume title<input value={title} onChange={(e) => setTitle(e.target.value)} /></label>
          <label>
            Template
            <select value={template} onChange={(e) => setTemplate(e.target.value)}>
              {Object.keys(templateAccents).map((item) => (
                <option value={item} key={item}>{item[0].toUpperCase() + item.slice(1)}</option>
              ))}
            </select>
          </label>
        </div>

        <h3>Personal Information</h3>
        <div className="form-grid">{fields(data.personal, ['personal'])}</div>

        <div className="summary-section mt-8 mb-8">
          <div className="summary-header">
            <div>
              <h3 className="summary-title">Professional Summary</h3>
              <p className="summary-subtitle">A brief 2-3 sentence overview of your career.</p>
            </div>
            <button type="button" className="btn-secondary-small" onClick={() => ai('summary', 'summary')} disabled={busy || pdfBusy}>
              <Sparkles size={14} /> Generate with AI
            </button>
          </div>
          <textarea
            rows="5"
            className="summary-textarea"
            value={data.summary || ''}
            onChange={(e) => set('summary', e.target.value)}
            placeholder="e.g. Passionate Product Designer with 6+ years..."
          />
        </div>

        {groups.map(([key, label, keys]) => (
          <div className="repeat-section" key={key}>
            <div className="section-head">
              <h3>{label}</h3>
              <button type="button" className="text-btn" onClick={() => add(key)}><Plus size={15} /> Add</button>
            </div>
            {(data[key] || []).map((item, index) => (
              <div className="repeat-card" key={index}>
                <button type="button" className="remove-btn" onClick={() => remove(key, index)}>
                  <Trash2 size={15} />
                </button>
                <div className="form-grid">
                  {keys.map((field) => (
                    <label key={field}>
                      {field.replaceAll('_', ' ')}
                      {['description', 'responsibilities', 'achievements'].includes(field) ? (
                        <textarea rows="3" value={item[field] || ''} onChange={(e) => update(key, index, field, e.target.value)} />
                      ) : (
                        <input
                          value={Array.isArray(item[field]) ? item[field].join(', ') : item[field] || ''}
                          onChange={(e) => update(key, index, field, field === 'technologies' ? e.target.value.split(',').map(x => x.trim()).filter(Boolean) : e.target.value)}
                        />
                      )}
                    </label>
                  ))}
                </div>
              </div>
            ))}
          </div>
        ))}

        <div className="section-head">
          <h3>Skills</h3>
          <button type="button" className="text-btn" onClick={() => add('skills')}><Plus size={15} /> Add skill</button>
        </div>
        {(data.skills || []).map((skill, index) => (
          <div className="skill-row" key={index}>
            <input
              value={typeof skill === 'string' ? skill : skill?.name || ''}
              onChange={(e) => setData(current => ({ ...current, skills: current.skills.map((s, i) => i === index ? e.target.value : s) }))}
              placeholder="Enter skill"
            />
            <button type="button" className="remove-btn" onClick={() => remove('skills', index)}>
              <Trash2 size={15} />
            </button>
          </div>
        ))}

        {msg && <p className="notice">{msg}</p>}
      </section>

      <aside className="preview-panel">
        <div className="flex items-center justify-between mb-3">
          <span className="eyebrow">LIVE PREVIEW</span>
          <button type="button" className="btn" onClick={downloadPDF} disabled={pdfBusy || busy}>
            {pdfBusy ? <><Loader2 size={16} className="spin" /> Preparing…</> : <><Download size={16} /> Download PDF</>}
          </button>
        </div>
        <div className="resume-preview-wrapper">
          <ResumePreview data={data} template={template} accent={templateAccents[template] || templateAccents.modern} />
        </div>
        <p className="muted small" style={{ marginTop: 12, textAlign: 'center' }}>
          Your latest changes are saved before the PDF is downloaded.
        </p>
      </aside>
    </div>
  );
}
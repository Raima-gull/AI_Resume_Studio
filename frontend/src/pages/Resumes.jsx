import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  FileText, Plus, Trash2, Download, Edit, Search,
  LayoutGrid, List, Clock, MoreVertical, ExternalLink,
  FileStack, Award, AlertTriangle, X
} from 'lucide-react';
import API from '../services/api';

const templateMeta = {
  modern:    { label: 'Modern',    color: 'var(--primary)' },
  minimal:   { label: 'Minimal',   color: 'var(--text-muted)' },
  corporate: { label: 'Corporate', color: 'var(--primary-hover)' },
  creative:  { label: 'Creative',  color: 'var(--accent)' },
  technical: { label: 'Technical', color: 'var(--accent-bright)' },
  elegant:   { label: 'Elegant',   color: 'var(--text-main)' },
};

// 🚨 SAMPLE DATA FOR DESIGN TESTING 🚨
const sampleData = [
  { id: 's1', title: 'Senior Software Engineer', template: 'technical', updated_at: new Date().toISOString() },
  { id: 's2', title: 'Product Designer (UX/UI)', template: 'creative', updated_at: new Date().toISOString() },
  { id: 's3', title: 'Marketing Executive', template: 'corporate', updated_at: new Date().toISOString() },
  { id: 's4', title: 'Computer Science Teacher', template: 'modern', updated_at: new Date().toISOString() },
];

export default function Resumes() {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, err] = useState('');
  const [query, setQuery] = useState('');
  const [view, setView] = useState('grid');
  const [filterTpl, setFilterTpl] = useState('all');
  const [openMenu, setOpenMenu] = useState(null);
  const [busyId, setBusyId] = useState(null);

  // Confirm modal state
  const [confirmOpen, setConfirmOpen] = useState(false);
  const [deleteTarget, setDeleteTarget] = useState(null);
  const [deleting, setDeleting] = useState(false);

  const load = () => {
    setLoading(true);
    API.get('/resumes')
      .then((r) => {
        // Agar API se data aya toh wo dikhao, warna sample data dikhao
        if (r.data && r.data.length > 0) {
          setItems(r.data);
        } else {
          setItems(sampleData);
        }
      })
      .catch((e) => {
        // Agar API fail ho jaye (ya token expire ho), tab bhi sample data dikhao
        setItems(sampleData);
      })
      .finally(() => setLoading(false));
  };

  useEffect(() => { load(); }, []);

  const askDelete = (item) => {
    setDeleteTarget(item);
    setConfirmOpen(true);
    setOpenMenu(null);
  };

  const confirmDelete = async () => {
    if (!deleteTarget) return;
    setDeleting(true);
    setBusyId(deleteTarget.id);
    try {
      await API.delete(`/resumes/${deleteTarget.id}`);
      setConfirmOpen(false);
      setDeleteTarget(null);
      load();
    } catch (e) {
      // Agar sample data delete karne ki koshish ki toh locally hata do
      if (deleteTarget.id.startsWith('s')) {
        setItems(items.filter(i => i.id !== deleteTarget.id));
        setConfirmOpen(false);
        setDeleteTarget(null);
      } else {
        err(e.response?.data?.detail || 'Could not delete resume');
      }
    } finally {
      setDeleting(false);
      setBusyId(null);
    }
  };

  const cancelDelete = () => {
    if (deleting) return;
    setConfirmOpen(false);
    setDeleteTarget(null);
  };

  const pdf = async (id) => {
    if (id.startsWith('s')) {
      alert("Yeh sample data hai, iski PDF download nahi ho sakti. Pehle naya resume banayein.");
      return;
    }
    setBusyId(id);
    try {
      const r = await API.get(`/pdf/resume/${id}`, { responseType: 'blob' });
      const u = URL.createObjectURL(r.data);
      const a = document.createElement('a');
      a.href = u;
      a.download = 'resume.pdf';
      a.click();
      URL.revokeObjectURL(u);
    } finally {
      setBusyId(null);
      setOpenMenu(null);
    }
  };

  const filtered = useMemo(() => {
    return items.filter((x) => {
      const matchQuery = (x.title || '').toLowerCase().includes(query.toLowerCase());
      const matchTpl = filterTpl === 'all' || x.template === filterTpl;
      return matchQuery && matchTpl;
    });
  }, [items, query, filterTpl]);

  const templateCounts = useMemo(() => {
    const map = {};
    items.forEach((x) => { map[x.template] = (map[x.template] || 0) + 1; });
    return map;
  }, [items]);

  const lastUpdated = items[0]?.updated_at
    ? new Date(items[0].updated_at).toLocaleDateString()
    : '—';

  return (
    <>
      {/* HERO */}
      <section className="mini-hero">
        <div className="mini-hero-bg"></div>
        <div className="mini-hero-left">
          <span className="eyebrow">DOCUMENT LIBRARY</span>
          <h1>
            Every version of your <span className="shimmer-text">professional story.</span>
          </h1>
          <p className="muted">
            Create, refine, and manage polished resumes — all in one organized workspace.
          </p>
          <div className="mini-hero-pills">
            <span><FileStack size={12} /> {items.length} document{items.length !== 1 ? 's' : ''}</span>
            <span><Clock size={12} /> Last updated {lastUpdated}</span>
            <span><Award size={12} /> {Object.keys(templateCounts).length} template{Object.keys(templateCounts).length !== 1 ? 's' : ''} used</span>
          </div>
        </div>
        <div className="mini-hero-actions">
          <Link className="btn" to="/app/editor">
            <Plus size={17} /> New resume
          </Link>
        </div>
      </section>

      {/* TOOLBAR */}
      {items.length > 0 && (
        <div className="lib-toolbar">
          <div className="lib-search">
            <Search size={16} />
            <input
              placeholder="Search resumes…"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
            {query && (
              <button onClick={() => setQuery('')} className="lib-clear">×</button>
            )}
          </div>

          <div className="lib-filters">
            <button
              className={`lib-filter-chip ${filterTpl === 'all' ? 'active' : ''}`}
              onClick={() => setFilterTpl('all')}
            >
              All <span>{items.length}</span>
            </button>
            {Object.entries(templateCounts).map(([t, c]) => (
              <button
                key={t}
                className={`lib-filter-chip ${filterTpl === t ? 'active' : ''}`}
                onClick={() => setFilterTpl(t)}
              >
                <span
                  className="lib-filter-dot"
                  style={{ background: templateMeta[t]?.color || 'var(--primary)' }}
                />
                {templateMeta[t]?.label || t} <span>{c}</span>
              </button>
            ))}
          </div>

          <div className="lib-view-toggle">
            <button
              className={view === 'grid' ? 'active' : ''}
              onClick={() => setView('grid')}
              title="Grid view"
            >
              <LayoutGrid size={16} />
            </button>
            <button
              className={view === 'list' ? 'active' : ''}
              onClick={() => setView('list')}
              title="List view"
            >
              <List size={16} />
            </button>
          </div>
        </div>
      )}

      {error && <p className="error">{error}</p>}

      {/* LOADING */}
      {loading && (
        <div className="lib-skeleton-grid">
          {[1, 2, 3].map((i) => (
            <div className="lib-skeleton" key={i}>
              <div className="lib-skel-preview"></div>
              <div className="lib-skel-body">
                <div className="lib-skel-line short"></div>
                <div className="lib-skel-line"></div>
                <div className="lib-skel-line tiny"></div>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* GRID VIEW */}
      {!loading && filtered.length > 0 && view === 'grid' && (
        <div className="resume-grid">
          {filtered.map((x, i) => {
            const tpl = templateMeta[x.template] || templateMeta.modern;
            const isBusy = busyId === x.id;
            return (
              <div
                className={`resume-tile ${isBusy ? 'busy' : ''}`}
                key={x.id}
                style={{ animationDelay: `${i * 0.04}s` }}
              >
                <div className="resume-tile-preview">
                  <div className="mini-sheet-live">
                    <div className="mini-header">
                      <div className="mini-dot" style={{ background: tpl.color }}></div>
                      <div className="mini-lines">
                        <div className="line w-70"></div>
                        <div className="line w-40"></div>
                      </div>
                    </div>
                    <div className="mini-body">
                      <div className="mini-col">
                        <div className="line w-100"></div>
                        <div className="line w-80"></div>
                        <div className="line w-90"></div>
                        <div className="line w-60"></div>
                      </div>
                      <div className="mini-col">
                        <div className="line w-100"></div>
                        <div className="line w-100"></div>
                        <div className="line w-60"></div>
                        <div className="line w-80"></div>
                      </div>
                    </div>
                  </div>

                  <div className="resume-tile-overlay">
                    <Link to={`/app/editor/${x.id}`} className="tile-overlay-btn primary">
                      <ExternalLink size={14} /> Open
                    </Link>
                    <button
                      className="tile-overlay-btn"
                      onClick={() => pdf(x.id)}
                      title="Download PDF"
                    >
                      <Download size={14} />
                    </button>
                  </div>

                  <span
                    className="resume-tile-pill"
                    style={{
                      background: `color-mix(in srgb, ${tpl.color} 10%, white)`,
                      color: tpl.color,
                      borderColor: `color-mix(in srgb, ${tpl.color} 30%, white)`,
                    }}
                  >
                    {tpl.label}
                  </span>
                </div>

                <div className="resume-tile-body">
                  <div className="resume-tile-title-row">
                    <h3 title={x.title || 'Untitled Resume'}>
                      {x.title || 'Untitled Resume'}
                    </h3>
                    <div className="resume-tile-menu-wrap">
                      <button
                        className="resume-tile-menu-btn"
                        onClick={() => setOpenMenu(openMenu === x.id ? null : x.id)}
                      >
                        <MoreVertical size={16} />
                      </button>
                      {openMenu === x.id && (
                        <div className="resume-tile-menu">
                          <Link to={`/app/editor/${x.id}`} onClick={() => setOpenMenu(null)}>
                            <Edit size={14} /> Edit
                          </Link>
                          <button onClick={() => pdf(x.id)}>
                            <Download size={14} /> Download PDF
                          </button>
                          <button className="danger" onClick={() => askDelete(x)}>
                            <Trash2 size={14} /> Delete
                          </button>
                        </div>
                      )}
                    </div>
                  </div>

                  <p className="resume-tile-meta">
                    <Clock size={12} />
                    Updated {x.updated_at ? new Date(x.updated_at).toLocaleDateString() : 'Just now'}
                  </p>

                  <div className="resume-tile-actions">
                    <Link className="btn small-btn" to={`/app/editor/${x.id}`}>
                      <Edit size={14} /> Edit
                    </Link>
                    <button title="Download PDF" onClick={() => pdf(x.id)}>
                      <Download size={16} />
                    </button>
                    <button title="Delete" onClick={() => askDelete(x)} className="danger">
                      <Trash2 size={16} />
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* LIST VIEW */}
      {!loading && filtered.length > 0 && view === 'list' && (
        <div className="resume-list-view">
          {filtered.map((x) => {
            const tpl = templateMeta[x.template] || templateMeta.modern;
            return (
              <div className="resume-list-row" key={x.id}>
                <div className="resume-list-icon">
                  <FileText size={18} />
                </div>
                <div className="resume-list-main">
                  <b>{x.title || 'Untitled Resume'}</b>
                  <small>
                    Updated {x.updated_at ? new Date(x.updated_at).toLocaleDateString() : 'Just now'}
                  </small>
                </div>
                <span
                  className="resume-tile-pill"
                  style={{
                    background: `color-mix(in srgb, ${tpl.color} 10%, white)`,
                    color: tpl.color,
                    borderColor: `color-mix(in srgb, ${tpl.color} 30%, white)`,
                  }}
                >
                  {tpl.label}
                </span>
                <div className="resume-list-actions">
                  <Link className="btn small-btn" to={`/app/editor/${x.id}`}>
                    <Edit size={14} /> Edit
                  </Link>
                  <button onClick={() => pdf(x.id)} title="Download PDF"><Download size={15} /></button>
                  <button onClick={() => askDelete(x)} title="Delete" className="danger"><Trash2 size={15} /></button>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {openMenu && <div className="lib-menu-backdrop" onClick={() => setOpenMenu(null)} />}

      {/* CONFIRM DELETE MODAL */}
      {confirmOpen && (
        <div className="modal-backdrop" onClick={cancelDelete} role="dialog" aria-modal="true">
          <div className="modal-card" onClick={(e) => e.stopPropagation()}>
            <button className="modal-close" onClick={cancelDelete} disabled={deleting} aria-label="Close">
              <X size={18} />
            </button>

            <div className="modal-icon-wrap">
              <AlertTriangle size={26} />
            </div>

            <h2 className="modal-title">Delete this resume?</h2>
            <p className="modal-desc">
              "<b>{deleteTarget?.title || 'Untitled Resume'}</b>" will be permanently removed.
              This action cannot be undone.
            </p>

            <div className="modal-actions">
              <button type="button" className="modal-btn modal-btn-ghost" onClick={cancelDelete} disabled={deleting}>
                Cancel
              </button>
              <button type="button" className="modal-btn modal-btn-danger" onClick={confirmDelete} disabled={deleting}>
                {deleting ? 'Deleting…' : 'Delete'}
              </button>
            </div>
          </div>
        </div>
      )}
    </>
  );
}
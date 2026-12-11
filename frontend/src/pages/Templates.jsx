import { Link } from 'react-router-dom';
import { ArrowRight, Sparkles, Eye, Star } from 'lucide-react';

const templates = [
  { id: 'modern', name: 'Modern Professional', desc: 'A confident, contemporary layout with clear hierarchy.', accent: '#6e1736', tag: 'Popular' },
  { id: 'minimal', name: 'Minimal Clean', desc: 'Quiet typography and generous whitespace.', accent: '#334155', tag: 'Classic' },
  { id: 'corporate', name: 'Corporate Executive', desc: 'Structured sections for established careers.', accent: '#1e3a5f', tag: 'Executive' },
  { id: 'creative', name: 'Creative Designer', desc: 'A more expressive editorial composition.', accent: '#b45378', tag: 'Bold' },
  { id: 'technical', name: 'Technical Developer', desc: 'A skills-forward format for technical profiles.', accent: '#256080', tag: 'Dev' },
  { id: 'elegant', name: 'Elegant Professional', desc: 'Refined spacing and centered name treatment.', accent: '#9a7445', tag: 'Refined' },
];

const names = ['Alex Morgan', 'Jordan Lee', 'Taylor Smith', 'Casey Reed', 'Morgan Chen', 'Jamie Parker'];

export default function Templates() {
  return (
    <>
      <div className="tpl-hero">
        <div className="tpl-hero-left">
          <span className="eyebrow">SIX DISTINCT STYLES</span>
          <h1>Find your <span className="shimmer-text">signature</span> look.</h1>
          <p className="muted">
            Pick a visual direction — your content stays editable across every template.
          </p>
          <div className="tpl-hero-pills">
            <span><Star size={12} /> Curated by designers</span>
            <span><Sparkles size={12} /> ATS-tested</span>
            <span><Eye size={12} /> Live preview</span>
          </div>
        </div>
        <Link className="btn tpl-hero-cta" to="/app/editor">
          Start a resume <ArrowRight size={16} />
        </Link>
      </div>

      <div className="template-grid">
        {templates.map(({ id, name, desc, accent, tag }, i) => (
          <div className="template-card" key={id} style={{ animationDelay: `${i * 0.05}s` }}>
            <div className={`template-preview t-${id}`}>
              <span className="template-tag" style={{ color: accent, borderColor: `${accent}30` }}>
                <Sparkles size={10} /> {tag}
              </span>

              {/* --- MINI PREVIEWS --- */}
              <div className="template-sheet" style={{ '--tpl-accent': accent }}>
                {id === 'modern' && (
                  <div className="ts-modern">
                    <div className="ts-modern-header" style={{ background: accent }}>
                      <div className="ts-name" style={{ color: '#fff' }}>{names[i]}</div>
                      <div className="ts-role">Product Designer</div>
                    </div>
                    <div className="ts-modern-body">
                      <div className="ts-modern-side">
                        <div className="ts-label" style={{ color: accent }}>SKILLS</div>
                        <div className="ts-line w-80"></div>
                        <div className="ts-line w-60"></div>
                      </div>
                      <div className="ts-modern-main">
                        <div className="ts-label" style={{ color: accent }}>EXP</div>
                        <div className="ts-line w-100"></div>
                        <div className="ts-line w-90"></div>
                      </div>
                    </div>
                  </div>
                )}
                {id === 'minimal' && (
                  <div className="ts-minimal">
                    <div className="ts-name" style={{ textAlign: 'center', color: '#111' }}>{names[i]}</div>
                    <hr style={{ borderColor: '#111', margin: '8px 0' }} />
                    <div className="ts-label" style={{ color: '#111', textAlign: 'center' }}>EXPERIENCE</div>
                    <div className="ts-line" style={{ width: '100%', background: '#111', height: '2px' }}></div>
                  </div>
                )}
                {id === 'corporate' && (
                  <div className="ts-corporate">
                    <div className="ts-corp-header" style={{ background: '#1e3a5f', padding: '10px' }}>
                      <div className="ts-name" style={{ color: '#fff' }}>{names[i]}</div>
                    </div>
                    <div className="ts-corp-body" style={{ padding: '8px' }}>
                      <div className="ts-label" style={{ color: '#1e3a5f' }}>PROFILE</div>
                      <div className="ts-line" style={{ width: '100%' }}></div>
                    </div>
                  </div>
                )}
                {id === 'creative' && (
                  <div className="ts-creative">
                    <div className="ts-cre-header" style={{ background: accent, padding: '10px' }}>
                      <div style={{ width: '20px', height: '20px', borderRadius: '50%', background: '#fff', marginBottom: '4px' }}></div>
                      <div className="ts-name" style={{ color: '#fff' }}>{names[i]}</div>
                    </div>
                    <div className="ts-cre-body" style={{ padding: '8px' }}>
                      <div className="ts-label" style={{ color: accent }}>ABOUT</div>
                      <div className="ts-line" style={{ width: '100%' }}></div>
                    </div>
                  </div>
                )}
                {id === 'technical' && (
                  <div className="ts-technical" style={{ padding: '10px', background: '#f8fafc' }}>
                    <div className="ts-name" style={{ fontFamily: 'monospace', fontSize: '7px' }}>const dev = new Dev();</div>
                    <div style={{ color: '#10b981', fontSize: '6px', marginTop: '8px' }}>➜ skills: ['React']</div>
                  </div>
                )}
                {id === 'elegant' && (
                  <div className="ts-elegant" style={{ padding: '12px' }}>
                    <div className="ts-name" style={{ textAlign: 'center', fontSize: '9px' }}>{names[i]}</div>
                    <div style={{ display: 'flex', justifyContent: 'center', gap: '4px', margin: '6px 0' }}>
                      <div style={{ height: '1px', width: '15px', background: '#cbd5e1' }}></div>
                      <div style={{ width: '3px', height: '3px', background: '#d4a017', borderRadius: '50%' }}></div>
                      <div style={{ height: '1px', width: '15px', background: '#cbd5e1' }}></div>
                    </div>
                    <div className="ts-line" style={{ width: '80%', margin: '0 auto' }}></div>
                  </div>
                )}
              </div>
              
              <Link className="tpl-hover-cta" to={`/app/editor?template=${id}`}>
                <ArrowRight size={14} /> Use this
              </Link>
            </div>
            <div className="template-info">
              <div className="template-meta">
                <span className="eyebrow">TEMPLATE 0{i + 1}</span>
                <span className="tpl-accent-dot" style={{ background: accent }} />
              </div>
              <h3>{name}</h3>
              <p>{desc}</p>
              <Link className="template-cta" to={`/app/editor?template=${id}`}>
                Use template <ArrowRight size={14} />
              </Link>
            </div>
          </div>
        ))}
      </div>
    </>
  );
}
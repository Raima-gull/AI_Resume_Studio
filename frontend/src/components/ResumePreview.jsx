import React from 'react';
import { Mail, Phone, MapPin, Linkedin, Github, Globe } from 'lucide-react';

// --- HELPERS ---
const asText = (v) => {
  if (Array.isArray(v)) return v.map(asText).filter(Boolean).join(' · ');
  if (v && typeof v === 'object') return v.name || v.title || v.description || '';
  return v == null ? '' : String(v).trim();
};

const hasContent = (v) => {
  if (v == null || v === '') return false;
  if (Array.isArray(v)) return v.some(hasContent);
  if (typeof v === 'object') return Object.values(v).some(hasContent);
  return String(v).trim().length > 0;
};

const normalizeList = (v) => {
  if (!Array.isArray(v)) {
    if (typeof v === 'string' && v.trim())
      return v.split(/[,;\n]/).map((i) => i.trim()).filter(Boolean);
    return [];
  }
  return v.flatMap((item) => {
    if (typeof item === 'string' && /[,;\n]/.test(item)) return item.split(/[,;\n]/);
    return [item];
  }).map((item) => (typeof item === 'string' ? item.trim() : item))
    .filter(hasContent);
};

// --- SHARED COMPONENTS ---
const ExperienceBlock = ({ x, accent }) => (
  <div className="mb-4">
    <div className="flex justify-between items-baseline mb-0.5">
      <div className="font-bold text-[12.5px] text-slate-900">{x.job_title}</div>
      <div className="text-[10px] text-slate-500 font-semibold">{x.start_date} – {x.end_date}</div>
    </div>
    <div className="text-[11px] font-semibold" style={{ color: accent }}>{x.company}</div>
    {x.description && <p className="text-[11px] text-slate-600 mt-1 mb-1.5 leading-relaxed">{x.description}</p>}
    {x.responsibilities && (
      <ul className="list-none p-0 m-0">
        {String(x.responsibilities).split('\n').filter(Boolean).map((b, j) => (
          <li key={j} className="text-[11px] text-slate-700 leading-relaxed mb-1 relative pl-3.5">
            <span className="absolute left-0 font-bold" style={{ color: accent }}>•</span> {b}
          </li>
        ))}
      </ul>
    )}
  </div>
);

// ✅ FIXED: SidebarList (Bullets perfectly aligned)
const SidebarList = ({ items, accent, light = false }) => (
  <ul className="flex flex-col gap-1.5 list-none p-0 m-0">
    {items.map((s, i) => (
      <li 
        key={i} 
        className={`text-[11px] font-medium flex items-start gap-2 ${light ? 'text-white/80' : 'text-slate-700'}`}
      >
        <span 
          className="w-1.5 h-1.5 rounded-full mt-[5px] flex-shrink-0" 
          style={{ backgroundColor: light ? '#fff' : accent }} 
        />
        <span className="leading-snug">{asText(s)}</span>
      </li>
    ))}
  </ul>
);

// ==========================================
// TEMPLATE 1: MODERN (Green Header + 2 Col)
// ==========================================
function ModernTemplate({ personal, contacts, summary, experience, education, skills, accent }) {
  return (
    <div id="resume-to-download" className="w-[794px] min-w-[794px] min-h-[1123px] bg-white shadow-2xl font-sans mx-auto overflow-hidden">
      <header className="px-10 py-8 flex justify-between items-start gap-6 relative text-white" style={{ backgroundColor: accent }}>
        <div className="absolute bottom-0 left-0 right-0 h-1.5 bg-[#d4a017]" />
        <div className="flex items-center gap-5 z-10">
          <div className="w-16 h-16 rounded-full flex items-center justify-center font-serif text-2xl font-bold bg-white/20 text-white border-2 border-white/30">
            {(personal.full_name || 'CV').split(' ').slice(0,2).map(w => w[0]).join('').toUpperCase()}
          </div>
          <div>
            <h1 className="font-serif text-3xl m-0 tracking-tight text-white">{personal.full_name || 'Your Name'}</h1>
            <div className="text-sm font-semibold uppercase tracking-wider mt-1 text-[#d4a017]">{personal.professional_title || 'Professional Title'}</div>
          </div>
        </div>
        <div className="flex flex-col gap-1.5 text-[11px] text-white/90 text-right z-10">
          {contacts.map((c, i) => (
            <div key={i} className="flex items-center gap-2 justify-end"><c.icon size={12} className="text-[#d4a017]" /> {c.val}</div>
          ))}
        </div>
      </header>
      <div className="grid grid-cols-[240px_1fr]">
        <aside className="p-8 bg-slate-50 border-r border-slate-200">
          {education.length > 0 && (
            <section className="mb-6">
              <h2 className="font-serif text-[11px] font-bold uppercase tracking-widest mb-3 pb-1 border-b-2 inline-block" style={{ color: accent, borderColor: '#d4a017' }}>Education</h2>
              {education.map((e, i) => (
                <div key={i} className="mb-3">
                  <div className="font-bold text-[12px] text-slate-900">{e.degree || 'Degree'}</div>
                  <div className="text-[11px] text-slate-600 font-semibold">{e.institute || ''}</div>
                </div>
              ))}
            </section>
          )}
          {skills.length > 0 && (
            <section className="mb-6">
              <h2 className="font-serif text-[11px] font-bold uppercase tracking-widest mb-3 pb-1 border-b-2 inline-block" style={{ color: accent, borderColor: '#d4a017' }}>Skills</h2>
              <SidebarList items={skills} accent={accent} />
            </section>
          )}
        </aside>
        <main className="p-8">
          {summary && (
            <section className="mb-6">
              <h2 className="font-serif text-[11px] font-bold uppercase tracking-widest mb-3 pb-1 border-b-2 inline-block" style={{ color: accent, borderColor: '#d4a017' }}>Professional Summary</h2>
              <p className="text-[12px] text-slate-600 leading-relaxed m-0 text-justify">{summary}</p>
            </section>
          )}
          {experience.length > 0 && (
            <section className="mb-6">
              <h2 className="font-serif text-[11px] font-bold uppercase tracking-widest mb-3 pb-1 border-b-2 inline-block" style={{ color: accent, borderColor: '#d4a017' }}>Experience</h2>
              {experience.map((x, i) => <ExperienceBlock key={i} x={x} accent={accent} />)}
            </section>
          )}
        </main>
      </div>
    </div>
  );
}

// ==========================================
// TEMPLATE 2: MINIMAL (Centered, Black & White)
// ==========================================
function MinimalTemplate({ personal, contacts, summary, experience, education, skills }) {
  return (
    <div id="resume-to-download" className="w-[794px] min-w-[794px] min-h-[1123px] bg-white shadow-2xl p-12 font-sans mx-auto">
      <div className="text-center mb-8">
        <h1 className="font-serif text-3xl tracking-[0.2em] uppercase text-slate-900 m-0">{personal.full_name || 'Your Name'}</h1>
        <div className="text-[13px] font-semibold text-slate-500 uppercase tracking-wider mt-2">{personal.professional_title}</div>
        <div className="flex justify-center flex-wrap gap-4 mt-4 text-[11px] text-slate-500">
          {contacts.map((c, i) => <span key={i}>{c.val}</span>)}
        </div>
        <hr className="border-t-2 border-slate-900 mt-6" />
      </div>
      {summary && (
        <div className="mb-6">
          <h2 className="text-center text-[11px] font-bold uppercase tracking-widest mb-2 text-slate-900">Professional Summary</h2>
          <p className="text-[12px] text-slate-600 leading-relaxed text-center max-w-[600px] mx-auto">{summary}</p>
        </div>
      )}
      {experience.length > 0 && (
        <div className="mb-6">
          <h2 className="text-center text-[11px] font-bold uppercase tracking-widest mb-3 text-slate-900">Experience</h2>
          {experience.map((x, i) => (
            <div key={i} className="mb-4">
              <div className="flex justify-between items-baseline border-b border-slate-200 pb-1 mb-1">
                <div className="font-bold text-[12.5px] text-slate-900">{x.job_title}</div>
                <div className="text-[10px] text-slate-500">{x.start_date} – {x.end_date}</div>
              </div>
              <div className="text-[11px] font-semibold text-slate-600 mb-1">{x.company}</div>
              {x.description && <p className="text-[11px] text-slate-600 leading-relaxed">{x.description}</p>}
            </div>
          ))}
        </div>
      )}
      {education.length > 0 && (
        <div className="mb-6">
          <h2 className="text-center text-[11px] font-bold uppercase tracking-widest mb-3 text-slate-900">Education</h2>
          {education.map((e, i) => (
            <div key={i} className="mb-2 text-center">
              <div className="font-bold text-[12px] text-slate-900">{e.degree}</div>
              <div className="text-[11px] text-slate-600">{e.institute}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

// ==========================================
// TEMPLATE 3: CORPORATE (Dark Banner + 2 Col)
// ==========================================
function CorporateTemplate({ personal, contacts, summary, experience, education, skills, accent }) {
  return (
    <div id="resume-to-download" className="w-[794px] min-w-[794px] min-h-[1123px] bg-white shadow-2xl font-sans mx-auto overflow-hidden">
      <header className="px-10 py-6 text-white" style={{ backgroundColor: '#1e3a5f' }}>
        <h1 className="font-serif text-2xl m-0 text-white">{personal.full_name || 'Your Name'}</h1>
        <div className="h-0.5 w-12 bg-[#fbbf24] mt-2 mb-3" />
        <div className="flex flex-wrap gap-4 text-[11px] text-white/80">
          {contacts.map((c, i) => <span key={i} className="flex items-center gap-1.5"><c.icon size={11} /> {c.val}</span>)}
        </div>
      </header>
      <div className="p-8">
        {summary && (
          <section className="mb-5">
            <h2 className="text-[11px] font-bold uppercase tracking-widest mb-2 pb-1 border-b border-slate-300 text-[#1e3a5f]">Profile</h2>
            <p className="text-[12px] text-slate-600 leading-relaxed">{summary}</p>
          </section>
        )}
        <div className="grid grid-cols-2 gap-8">
          <div>
            {experience.length > 0 && (
              <section>
                <h2 className="text-[11px] font-bold uppercase tracking-widest mb-2 pb-1 border-b border-slate-300 text-[#1e3a5f]">Experience</h2>
                {experience.map((x, i) => <ExperienceBlock key={i} x={x} accent={accent} />)}
              </section>
            )}
          </div>
          <div>
            {education.length > 0 && (
              <section className="mb-4">
                <h2 className="text-[11px] font-bold uppercase tracking-widest mb-2 pb-1 border-b border-slate-300 text-[#1e3a5f]">Education</h2>
                {education.map((e, i) => (
                  <div key={i} className="mb-2">
                    <div className="font-bold text-[12px] text-slate-900">{e.degree}</div>
                    <div className="text-[11px] text-slate-600">{e.institute}</div>
                  </div>
                ))}
              </section>
            )}
            {skills.length > 0 && (
              <section>
                <h2 className="text-[11px] font-bold uppercase tracking-widest mb-2 pb-1 border-b border-slate-300 text-[#1e3a5f]">Skills</h2>
                <div className="flex flex-wrap gap-1.5">
                  {skills.map((s, i) => (
                    <span key={i} className="text-[10px] px-2 py-0.5 bg-slate-100 text-slate-700 rounded">{asText(s)}</span>
                  ))}
                </div>
              </section>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

// ==========================================
// TEMPLATE 4: CREATIVE (Colored Sidebar)
// ==========================================
function CreativeTemplate({ personal, contacts, summary, experience, education, skills, accent }) {
  return (
    <div id="resume-to-download" className="w-[794px] min-w-[794px] min-h-[1123px] bg-white shadow-2xl font-sans mx-auto grid grid-cols-[260px_1fr] overflow-hidden">
      <aside className="p-8 text-white" style={{ backgroundColor: accent }}>
        <div className="w-20 h-20 rounded-2xl bg-white/20 flex items-center justify-center mx-auto mb-4 text-2xl font-bold text-white">
          {(personal.full_name || 'CV').split(' ').slice(0,2).map(w => w[0]).join('').toUpperCase()}
        </div>
        <h1 className="font-serif text-xl text-center text-white leading-tight">{personal.full_name || 'Your Name'}</h1>
        <div className="text-[11px] text-center text-white/80 mt-1 mb-6">{personal.professional_title}</div>
        <div className="flex flex-col gap-2 text-[10px] text-white/80 mb-6">
          {contacts.map((c, i) => <div key={i} className="flex items-center gap-2"><c.icon size={11} /> {c.val}</div>)}
        </div>
        {skills.length > 0 && (
          <div className="mb-5">
            <h2 className="text-[10px] font-bold uppercase tracking-widest text-white/90 mb-2">Skills</h2>
            <SidebarList items={skills} accent="#fff" light />
          </div>
        )}
      </aside>
      <main className="p-8">
        {summary && (
          <section className="mb-5">
            <h2 className="text-[11px] font-bold uppercase tracking-widest mb-2 pb-1 border-b-2 inline-block" style={{ color: accent, borderColor: accent }}>About Me</h2>
            <p className="text-[12px] text-slate-600 leading-relaxed">{summary}</p>
          </section>
        )}
        {experience.length > 0 && (
          <section>
            <h2 className="text-[11px] font-bold uppercase tracking-widest mb-3 pb-1 border-b-2 inline-block" style={{ color: accent, borderColor: accent }}>Experience</h2>
            {experience.map((x, i) => <ExperienceBlock key={i} x={x} accent={accent} />)}
          </section>
        )}
      </main>
    </div>
  );
}

// ==========================================
// TEMPLATE 5: TECHNICAL (Developer Code Style)
// ==========================================
function TechnicalTemplate({ personal, contacts, summary, experience, skills }) {
  return (
    <div id="resume-to-download" className="w-[794px] min-w-[794px] min-h-[1123px] bg-[#f8fafc] shadow-2xl font-mono mx-auto p-12 text-slate-800">
      <div className="mb-8 border-b border-slate-300 pb-6">
        <h1 className="text-2xl font-bold m-0 text-slate-900">
          <span className="text-emerald-600">const</span> {personal.full_name?.replace(/\s/g, '') || 'Developer'} <span className="text-slate-500">=</span> <span className="text-blue-600">new</span> Developer();
        </h1>
        <p className="text-slate-500 mt-2 text-sm">{personal.professional_title}</p>
        <div className="flex flex-wrap gap-4 mt-4 text-xs text-slate-600">
          {contacts.map((c, i) => <span key={i} className="flex items-center gap-1.5"><c.icon size={12} /> {c.val}</span>)}
        </div>
      </div>
      <div className="mb-6">
        <h2 className="text-sm font-bold text-slate-900 mb-2">// SUMMARY</h2>
        <p className="text-xs text-slate-600 leading-relaxed bg-slate-100 p-4 rounded border border-slate-200">{summary}</p>
      </div>
      <div className="mb-6">
        <h2 className="text-sm font-bold text-slate-900 mb-2">// EXPERIENCE</h2>
        {experience.map((x, i) => (
          <div key={i} className="mb-4 pl-4 border-l-2 border-emerald-500">
            <div className="flex justify-between items-baseline mb-1">
              <div className="font-bold text-[13px] text-slate-900">{x.job_title}</div>
              <div className="text-[11px] text-slate-500">{x.start_date} – {x.end_date}</div>
            </div>
            <div className="text-xs text-blue-600 font-semibold mb-2">{x.company}</div>
            {x.description && <div className="text-xs text-slate-600">{x.description}</div>}
          </div>
        ))}
      </div>
    </div>
  );
}

// ==========================================
// TEMPLATE 6: ELEGANT (Centered Serif + Gold)
// ==========================================
function ElegantTemplate({ personal, contacts, summary, experience, education, skills }) {
  return (
    <div id="resume-to-download" className="w-[794px] min-w-[794px] min-h-[1123px] bg-[#fffdf8] shadow-2xl font-serif mx-auto p-12 text-slate-800 border-[12px] border-white">
      <div className="text-center mb-10">
        <div className="text-[10px] tracking-[0.3em] uppercase text-slate-400 mb-2">Curriculum Vitae</div>
        <h1 className="text-4xl font-bold text-slate-900 m-0 tracking-wide">{personal.full_name || 'Your Name'}</h1>
        <div className="text-sm italic text-slate-500 mt-2">{personal.professional_title}</div>
        <div className="flex justify-center items-center gap-4 mt-6">
          <div className="h-px w-16 bg-slate-300" />
          <div className="w-2 h-2 rounded-full bg-[#d4a017]" />
          <div className="h-px w-16 bg-slate-300" />
        </div>
        <div className="flex justify-center flex-wrap gap-4 mt-4 text-[11px] text-slate-500 font-sans uppercase tracking-wider">
          {contacts.map((c, i) => <span key={i}>{c.val}</span>)}
        </div>
      </div>
      <div className="mb-6">
        <h2 className="text-center text-[11px] font-bold uppercase tracking-[0.2em] text-slate-800 mb-3">Profile</h2>
        <p className="text-[12.5px] leading-relaxed text-center text-slate-600 italic px-8">{summary}</p>
      </div>
      <div className="mb-6">
        <h2 className="text-center text-[11px] font-bold uppercase tracking-[0.2em] text-slate-800 mb-4">Experience</h2>
        {experience.map((x, i) => (
          <div key={i} className="mb-5 text-center">
            <div className="font-bold text-[13px] text-slate-900">{x.job_title}</div>
            <div className="text-[12px] text-slate-600 italic">{x.company} <span className="text-[10px] text-slate-400">({x.start_date} – {x.end_date})</span></div>
            <p className="text-[11.5px] text-slate-600 mt-2 max-w-[600px] mx-auto">{x.description}</p>
          </div>
        ))}
      </div>
      <div className="grid grid-cols-2 gap-8 mt-10">
        <div>
          <h2 className="text-[11px] font-bold uppercase tracking-[0.2em] text-slate-800 mb-3 border-b border-slate-200 pb-2">Education</h2>
          {education.map((e, i) => (
            <div key={i} className="mb-3">
              <div className="font-bold text-[12px] text-slate-900">{e.degree}</div>
              <div className="text-[11px] text-slate-500 italic">{e.institute}</div>
            </div>
          ))}
        </div>
        <div>
          <h2 className="text-[11px] font-bold uppercase tracking-[0.2em] text-slate-800 mb-3 border-b border-slate-200 pb-2">Skills</h2>
          <p className="text-[11.5px] text-slate-600 leading-loose">
            {skills.map(asText).join(' • ')}
          </p>
        </div>
      </div>
    </div>
  );
}

// --- MAIN EXPORT ---
export default function ResumePreview({ data, template = 'modern', accent = '#0f5132' }) {
  if (!data) return null;
  const personal = data.personal || {};
  const contacts = [
    { icon: Mail, val: personal.email }, { icon: Phone, val: personal.phone },
    { icon: MapPin, val: personal.address }, { icon: Linkedin, val: personal.linkedin },
    { icon: Github, val: personal.github }, { icon: Globe, val: personal.portfolio },
  ].filter(c => c.val && String(c.val).trim());

  const skills = normalizeList(data.skills);
  const achievements = normalizeList(data.achievements);
  const education = normalizeList(data.education);
  const experience = normalizeList(data.experience);

  const props = { personal, contacts, summary: data.summary, experience, education, skills, achievements, accent };

  if (template === 'minimal') return <MinimalTemplate {...props} />;
  if (template === 'corporate') return <CorporateTemplate {...props} />;
  if (template === 'creative') return <CreativeTemplate {...props} />;
  if (template === 'technical') return <TechnicalTemplate {...props} />;
  if (template === 'elegant') return <ElegantTemplate {...props} />;
  
  return <ModernTemplate {...props} />;
}
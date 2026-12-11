import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  FileText, Plus, ArrowUpRight, Sparkles, ScanSearch, Mail,
  Clock, TrendingUp, Award, Target, ChevronRight, CheckCircle2,
  Lightbulb, Rocket, Briefcase, GraduationCap, User
} from 'lucide-react';
import API from '../services/api';
import { useAuth } from '../context/AuthContext';

const tips = [
  { icon: Target, title: 'Tailor every application', text: 'Match keywords from the job description to boost ATS scores by up to 40%.' },
  { icon: TrendingUp, title: 'Numbers tell stronger stories', text: 'Quantify achievements — "increased revenue 30%" beats "improved revenue".' },
  { icon: Award, title: 'Lead with impact', text: 'Start each bullet with an action verb: led, built, shipped, scaled.' },
];

export default function Dashboard() {
  const { user } = useAuth();
  const [items, setItems] = useState([]);
  const [now, setNow] = useState(new Date());
  const [tipIndex, setTipIndex] = useState(0);

  useEffect(() => {
    API.get('/resumes').then((r) => setItems(r.data)).catch(() => {});
  }, []);

  useEffect(() => {
    const t = setInterval(() => setNow(new Date()), 60000);
    return () => clearInterval(t);
  }, []);

  useEffect(() => {
    const t = setInterval(() => setTipIndex(i => (i + 1) % tips.length), 6000);
    return () => clearInterval(t);
  }, []);

  const firstName = user?.name?.split(' ')[0] || 'there';
  const greeting = now.getHours() < 12 ? 'Good morning' : now.getHours() < 18 ? 'Good afternoon' : 'Good evening';
  const lastUpdated = items[0]?.updated_at ? new Date(items[0].updated_at).toLocaleDateString() : '—';
  const ActiveTip = tips[tipIndex];
  const progress = Math.min(items.length * 25, 100);

  return (
    <div className="flex flex-col gap-6 pb-10">

      {/* ══════════════════════════════════════
          PREMIUM HERO (Dark Emerald & Gold)
          ══════════════════════════════════════ */}
      <section className="relative overflow-hidden rounded-3xl bg-gradient-to-br from-[#0a1f17] via-[#0f5132] to-[#1a7a4d] p-8 md:p-10 text-white shadow-2xl shadow-emerald-900/20">
        {/* Background Blobs */}
        <div className="absolute inset-0 pointer-events-none">
          <div className="absolute -top-32 -right-20 h-80 w-80 rounded-full bg-[#b8860b] opacity-20 blur-3xl animate-pulse" />
          <div className="absolute -bottom-32 left-10 h-72 w-72 rounded-full bg-[#4ade80] opacity-10 blur-3xl animate-pulse" style={{ animationDelay: '2s' }} />
        </div>

        <div className="relative z-10 grid grid-cols-1 lg:grid-cols-2 gap-8 items-center">
          {/* Left Content */}
          <div>
            <div className="flex flex-wrap items-center gap-3 mb-6">
              <span className="inline-flex items-center gap-2 rounded-full bg-white/10 px-4 py-1.5 text-xs font-semibold backdrop-blur-md border border-white/20">
                <span className="h-2 w-2 rounded-full bg-green-400 animate-pulse" />
                {greeting} · {now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
              </span>
              <span className="inline-flex items-center gap-1.5 rounded-full bg-[#b8860b]/30 px-3 py-1.5 text-[11px] font-bold tracking-wide text-[#d4a017] border border-[#b8860b]/50">
                <Sparkles size={12} /> {items.length > 0 ? 'Progress in motion' : 'Ready to begin'}
              </span>
            </div>

            <h1 className="font-serif text-4xl md:text-5xl leading-tight tracking-tight mb-4">
              {greeting},<br />
              <span className="bg-clip-text text-transparent bg-gradient-to-r from-white via-[#d4a017] to-white animate-[shimmer_4s_linear_infinite] bg-[length:500px_auto]">
                {firstName}.
              </span>
            </h1>

            <p className="text-white/80 text-base md:text-lg max-w-md mb-8">
              {items.length > 0
                ? `You have ${items.length} resume${items.length !== 1 ? 's' : ''} in your studio. Ready to refine another?`
                : "Your next opportunity starts with a great story. Let's build your first resume."}
            </p>

            <div className="flex flex-wrap gap-3 mb-8">
              <Link className="inline-flex items-center gap-2 rounded-xl bg-[#d4a017] px-6 py-3 text-sm font-bold text-white shadow-lg shadow-[#b8860b]/40 transition-all hover:-translate-y-1 hover:bg-[#b8860b] hover:shadow-xl" to="/app/editor">
                <Plus size={18} /> Create resume
              </Link>
              <Link className="inline-flex items-center gap-2 rounded-xl bg-white/10 px-6 py-3 text-sm font-bold text-white backdrop-blur-md border border-white/20 transition-all hover:-translate-y-1 hover:bg-white/20 hover:border-[#d4a017]" to="/app/ai">
                <Sparkles size={16} /> Try AI builder
              </Link>
            </div>

            {/* Progress Bar */}
            <div className="max-w-md rounded-2xl bg-white/5 p-5 backdrop-blur-md border border-white/10">
              <div className="flex items-center justify-between text-xs font-semibold text-white/80 mb-3">
                <span>Workspace progress</span>
                <span className="text-[#d4a017]">{progress}%</span>
              </div>
              <div className="h-2 w-full overflow-hidden rounded-full bg-white/10 mb-3">
                <div className="h-full rounded-full bg-gradient-to-r from-[#b8860b] to-[#d4a017] transition-all duration-1000 ease-out shadow-[0_0_12px_rgba(184,134,11,0.6)]" style={{ width: `${progress}%` }} />
              </div>
              <p className="flex items-center gap-2 text-[11.5px] text-white/60">
                <CheckCircle2 size={14} className="text-[#d4a017]" />
                {items.length === 0
                  ? 'Create your first resume to unlock insights'
                  : items.length < 3
                  ? `${3 - items.length} more resume${3 - items.length !== 1 ? 's' : ''} to unlock all insights`
                  : 'All insights unlocked'}
              </p>
            </div>
          </div>

          {/* Right Visual (3D Resume) */}
          <div className="relative h-[360px] hidden lg:flex items-center justify-center">
            <div className="absolute h-[320px] w-[320px] rounded-full bg-[#b8860b] opacity-20 blur-3xl animate-pulse" />
            
            {/* Tilted Back Card */}
            <div className="absolute w-[210px] h-[280px] rounded-xl bg-white/10 border border-white/20 backdrop-blur-sm -rotate-12 translate-x-[-20px] translate-y-[10px] shadow-2xl" />
            
            {/* Main Resume Card */}
            <div className="relative w-[220px] h-[290px] rounded-xl bg-white p-5 shadow-2xl animate-[float_5s_ease-in-out_infinite] overflow-hidden">
              <div className="flex items-center gap-3 mb-4">
                <div className="flex h-10 w-10 items-center justify-center rounded-full bg-gradient-to-br from-[#0f5132] to-[#1a7a4d] text-white">
                  <User size={18} />
                </div>
                <div className="flex-1 space-y-2">
                  <div className="h-2 w-full rounded-full bg-gray-200" />
                  <div className="h-2 w-2/3 rounded-full bg-gray-200" />
                </div>
              </div>
              <div className="h-px w-full bg-[#0f5132]/20 my-4" />
              <div className="mb-4">
                <div className="flex items-center gap-1.5 text-[7.5px] font-bold tracking-wider text-[#0f5132] mb-2">
                  <Briefcase size={10} className="text-[#b8860b]" /> EXPERIENCE
                </div>
                <div className="space-y-1.5">
                  <div className="h-1.5 w-full rounded-full bg-gray-200" />
                  <div className="h-1.5 w-5/6 rounded-full bg-gray-200" />
                  <div className="h-1.5 w-2/3 rounded-full bg-gray-200" />
                </div>
              </div>
              <div className="mb-4">
                <div className="flex items-center gap-1.5 text-[7.5px] font-bold tracking-wider text-[#0f5132] mb-2">
                  <GraduationCap size={10} className="text-[#b8860b]" /> EDUCATION
                </div>
                <div className="space-y-1.5">
                  <div className="h-1.5 w-full rounded-full bg-gray-200" />
                  <div className="h-1.5 w-1/2 rounded-full bg-gray-200" />
                </div>
              </div>
              <div>
                <div className="flex items-center gap-1.5 text-[7.5px] font-bold tracking-wider text-[#0f5132] mb-2">
                  <Sparkles size={10} className="text-[#b8860b]" /> SKILLS
                </div>
                <div className="flex gap-1.5">
                  <div className="h-2 w-6 rounded-md bg-[#e6f2ec] border border-[#b8d9c9]" />
                  <div className="h-2 w-8 rounded-md bg-[#faf3e0] border border-[#b8860b]/30" />
                  <div className="h-2 w-5 rounded-md bg-[#e6f2ec] border border-[#b8d9c9]" />
                </div>
              </div>
              <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/40 to-transparent -translate-x-full animate-[resumeShine_6s_ease-in-out_infinite]" />
            </div>

            {/* Floating Badges */}
            <div className="absolute top-10 left-0 flex items-center gap-2 rounded-full bg-white/95 px-4 py-2 text-xs font-bold text-[#0f5132] shadow-xl backdrop-blur-md animate-[float_4s_ease-in-out_infinite]">
              <CheckCircle2 size={14} className="text-green-500" /> ATS 94
            </div>
            <div className="absolute top-1/2 right-0 flex items-center gap-2 rounded-full bg-white/95 px-4 py-2 text-xs font-bold text-[#b8860b] shadow-xl backdrop-blur-md animate-[float_4s_1s_ease-in-out_infinite]">
              <Award size={14} className="text-[#d4a017]" /> Top 5%
            </div>
            <div className="absolute bottom-10 left-4 flex items-center gap-2 rounded-full bg-white/95 px-4 py-2 text-xs font-bold text-[#0f5132] shadow-xl backdrop-blur-md animate-[float_4s_2s_ease-in-out_infinite]">
              <Sparkles size={14} className="text-[#b8860b]" /> AI refined
            </div>
          </div>
        </div>
      </section>

      {/* ══════════════════════════════════════
          STATS ROW
          ══════════════════════════════════════ */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
        <Stat icon={FileText} label="Total resumes" value={items.length} trend={items.length > 0 ? '+2 this month' : 'Start building'} accent="primary" />
        <Stat icon={Clock} label="Last updated" value={lastUpdated} trend="Recent activity" accent="accent" />
        <Stat icon={Rocket} label="AI tools available" value="6" trend="All unlocked" accent="primary" />
      </div>

      {/* ══════════════════════════════════════
          MAIN GRID
          ══════════════════════════════════════ */}
      <div className="grid grid-cols-1 lg:grid-cols-[1.5fr_1fr] gap-6">
        
        {/* Recent Resumes Panel */}
        <section className="rounded-2xl border border-gray-100 bg-white p-6 shadow-sm">
          <div className="mb-6 flex items-center justify-between">
            <div>
              <span className="text-[11px] font-bold uppercase tracking-wider text-[#b8860b]">Your Documents</span>
              <h2 className="font-serif text-xl text-gray-900 mt-1">Recent resumes</h2>
            </div>
            <Link className="flex items-center gap-1 text-xs font-bold text-[#0f5132] hover:underline" to="/app/resumes">
              View all <ArrowUpRight size={14} />
            </Link>
          </div>

          <div className="flex flex-col gap-2">
            {items.length ? (
              items.slice(0, 4).map((x, i) => (
                <Link 
                  key={x.id}
                  to={`/app/editor/${x.id}`}
                  className="group flex items-center gap-4 rounded-xl border border-transparent p-3 transition-all hover:bg-gray-50 hover:border-gray-200 hover:translate-x-1"
                >
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-[#e6f2ec] text-[#0f5132] transition-transform group-hover:scale-110">
                    <FileText size={18} />
                  </div>
                  <div className="min-w-0 flex-1">
                    <b className="block truncate text-sm font-semibold text-gray-900">{x.title}</b>
                    <span className="mt-0.5 block text-[11px] text-gray-500">
                      Updated {new Date(x.updated_at).toLocaleDateString()}
                    </span>
                  </div>
                  <span className="rounded-md bg-[#faf3e0] px-2 py-1 text-[10px] font-bold uppercase tracking-wide text-[#b8860b]">
                    {x.template}
                  </span>
                  <ChevronRight size={16} className="text-gray-400 transition-all group-hover:translate-x-1 group-hover:text-[#b8860b]" />
                </Link>
              ))
            ) : (
              <div className="flex flex-col items-center justify-center py-12 text-center">
                <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-2xl bg-[#e6f2ec] text-[#0f5132] animate-bounce">
                  <FileText size={28} />
                </div>
                <h3 className="text-base font-bold text-gray-900">Your first resume is waiting.</h3>
                <p className="mt-1 mb-5 text-sm text-gray-500">Create a resume and keep all your versions organized here.</p>
                <Link className="inline-flex items-center gap-2 rounded-xl bg-[#0f5132] px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-[#0a3d26]" to="/app/editor">
                  <Plus size={16} /> Create your first resume
                </Link>
              </div>
            )}
          </div>
        </section>

        {/* Quick Actions Panel */}
        <section className="rounded-2xl border border-gray-100 bg-white p-6 shadow-sm">
          <span className="text-[11px] font-bold uppercase tracking-wider text-[#b8860b]">Quick Actions</span>
          <h2 className="font-serif text-xl text-gray-900 mt-1 mb-4">Make your next move.</h2>
          
          <div className="flex flex-col gap-1">
            <Quick to="/app/ai" icon={Sparkles} title="AI writing assistant" text="Improve your resume content" />
            <Quick to="/app/ats" icon={ScanSearch} title="Check ATS compatibility" text="Analyze a PDF against a role" />
            <Quick to="/app/letters" icon={Mail} title="Write a cover letter" text="Create a tailored application" />
          </div>
        </section>
      </div>

      {/* ══════════════════════════════════════
          TIP BANNER
          ══════════════════════════════════════ */}
      <div key={tipIndex} className="relative flex flex-col md:flex-row items-start md:items-center gap-4 rounded-2xl border border-[#e3ebe6] bg-gradient-to-r from-[#e6f2ec] to-[#faf3e0] p-6 shadow-sm animate-[fadeUp_0.5s_both]">
        <div className="absolute -top-1/2 -right-20 h-64 w-64 rounded-full bg-[#b8860b]/10 blur-3xl pointer-events-none" />
        <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-white text-[#b8860b] shadow-sm animate-[float_4s_ease-in-out_infinite] z-10">
          <Lightbulb size={22} />
        </div>
        <div className="flex-1 z-10">
          <b className="block text-sm font-bold text-gray-900 mb-1">{ActiveTip.title}</b>
          <p className="text-sm text-gray-600 leading-relaxed m-0">{ActiveTip.text}</p>
        </div>
        <div className="flex gap-1.5 z-10 self-end md:self-center">
          {tips.map((_, i) => (
            <button 
              key={i} 
              className={`h-2 rounded-full transition-all ${i === tipIndex ? 'w-6 bg-[#0f5132]' : 'w-2 bg-[#c9d6cf]'}`}
              onClick={() => setTipIndex(i)} 
              aria-label={`Tip ${i + 1}`} 
            />
          ))}
        </div>
      </div>

    </div>
  );
}

function Stat({ icon: Icon, label, value, trend, accent }) {
  const isPrimary = accent === 'primary';
  return (
    <div className="group relative flex items-center gap-4 overflow-hidden rounded-2xl border border-gray-100 bg-white p-5 shadow-sm transition-all hover:-translate-y-1 hover:shadow-md hover:border-[#b8d9c9]">
      <div className={`flex h-12 w-12 shrink-0 items-center justify-center rounded-xl transition-all group-hover:scale-110 ${isPrimary ? 'bg-[#e6f2ec] text-[#0f5132]' : 'bg-[#faf3e0] text-[#b8860b]'}`}>
        <Icon size={22} />
      </div>
      <div className="flex-1">
        <span className="block text-[11px] font-bold uppercase tracking-wider text-gray-500 mb-1">{label}</span>
        <b className="block font-serif text-2xl text-gray-900 leading-tight">{value}</b>
        {trend && <span className="text-[11px] font-semibold text-[#b8860b] mt-1 block">{trend}</span>}
      </div>
      <TrendingUp size={16} className="text-gray-300 opacity-0 transition-all group-hover:opacity-100 group-hover:translate-x-1 group-hover:text-[#b8860b]" />
    </div>
  );
}

function Quick({ to, icon: Icon, title, text }) {
  return (
    <Link className="group flex items-center gap-4 rounded-xl p-3 transition-all hover:bg-gray-50 hover:translate-x-1" to={to}>
      <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-[#e6f2ec] to-[#faf3e0] text-[#0f5132] transition-all group-hover:scale-110 group-hover:bg-[#b8860b] group-hover:text-white">
        <Icon size={18} />
      </div>
      <div className="flex-1">
        <b className="block text-sm font-semibold text-gray-900">{title}</b>
        <small className="block text-[12px] text-gray-500 mt-0.5">{text}</small>
      </div>
      <ArrowUpRight size={16} className="text-gray-400 transition-all group-hover:text-[#b8860b] group-hover:-translate-y-1 group-hover:translate-x-1" />
    </Link>
  );
}
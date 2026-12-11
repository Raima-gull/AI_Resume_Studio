import { Link } from 'react-router-dom';
import { 
  ArrowRight, Sparkles, ScanSearch, FileText, Star, Shield, Zap, LayoutTemplate, 
  CheckCircle2 
} from 'lucide-react';

export default function Home() {
  return (
    <div className="landing-page">
      <div className="bg-blob blob-1"></div>
      <div className="bg-blob blob-2"></div>

      <nav className="landing-nav">
        <Link to="/" className="brand">
          <span className="brand-icon">✦</span> Resume<span>Studio</span>
        </Link>
        <div className="nav-links">
          <a href="#features">Features</a>
          <a href="#templates">Templates</a>
          <Link to="/login">Sign in</Link>
          <Link className="btn" to="/register">
            Get Started <ArrowRight size={16} />
          </Link>
        </div>
      </nav>

      {/* HERO SECTION */}
      <section className="hero">
        <div className="hero-copy">
          <span className="pill">
            <Sparkles size={13} /> TRUSTED BY AMBITIOUS PROFESSIONALS
          </span>
          <h1>
            Your Career Story,<br />
            <em className="shimmer-text">Beautifully Told.</em>
          </h1>
          <p>
            Build executive-grade, ATS-optimized resumes with the power of AI.
            Designed to open doors and make first impressions count.
          </p>
          <div className="hero-actions">
            <Link className="btn" to="/register">
              Build My Resume <ArrowRight size={17} />
            </Link>
            <a className="btn secondary" href="#templates">
              Explore Templates
            </a>
          </div>
          
          <div className="hero-trust">
            <div className="trust-avatars">
              <span>AM</span><span>JL</span><span>TS</span><span>+9k</span>
            </div>
            <div className="trust-text">
              <div className="stars">
                {[...Array(5)].map((_, i) => <Star key={i} size={13} fill="currentColor" />)}
              </div>
              <small>Rated 4.9 · 9,000+ professionals</small>
            </div>
          </div>
        </div>

        {/* ROBOT & FLOATING CARDS (Styled per Emerald Theme) */}
        <div className="hero-visual">
          <div className="robot-character">
            <div className="robot-head">
              <div className="robot-eye"></div>
              <div className="robot-eye"></div>
              <div className="robot-antenna"></div>
            </div>
            <div className="robot-body">
              <div className="robot-doc"></div>
            </div>
            <div className="robot-shadow"></div>
          </div>
          
          <div className="floating-card card-1">
            <Sparkles size={16} /> AI Writing Coach
          </div>
          <div className="floating-card card-2">
            <CheckCircle2 size={16} /> ATS Score: 94
          </div>
          <div className="floating-card card-3">
            <Zap size={16} /> 2-min build
          </div>
        </div>
      </section>

      {/* LOGO STRIP */}
      <section className="logo-strip">
        <span>POWERING CAREERS AT</span>
        <div className="logo-row">
          {['Google', 'Stripe', 'Airbnb', 'Notion', 'Linear', 'Figma'].map(x => (
            <span key={x}>{x}</span>
          ))}
        </div>
      </section>

      {/* FEATURES */}
      <section id="features" className="features">
        <div className="center-heading">
          <span className="eyebrow">ONE STUDIO · EVERY ADVANTAGE</span>
          <h2>Everything to move your career forward.</h2>
          <p>From first draft to final offer — crafted with precision.</p>
        </div>
        <div className="feature-grid">
          <Feature icon={FileText} title="Resume Builder" text="Create, refine, and manage polished resumes with ease." />
          <Feature icon={Sparkles} title="AI Writing Assistant" text="Draft and refine content with a locally-hosted model." />
          <Feature icon={ScanSearch} title="ATS Analysis" text="Get a detailed score and keyword recommendations." />
          <Feature icon={LayoutTemplate} title="Six Curated Templates" text="Choose a distinct layout and export as PDF." />
        </div>
      </section>

      {/* HOW IT WORKS */}
      <section className="how-section">
        <div className="center-heading">
          <span className="eyebrow">THREE STEPS TO A STANDOUT RESUME</span>
          <h2>From blank page to interview-ready.</h2>
        </div>
        <div className="how-grid">
          <Step n="01" icon={Zap} title="Describe yourself" text="Tell us about your background in plain words — or upload an existing CV." />
          <Step n="02" icon={Sparkles} title="Let AI organize" text="Get a polished, structured CV tailored to your industry in seconds." />
          <Step n="03" icon={Shield} title="Review & export" text="Edit any field, verify every detail, and download your final PDF." />
        </div>
      </section>

      {/* TEMPLATES */}
      <section id="templates" className="template-strip">
        <span className="eyebrow">DESIGNED TO STAND OUT</span>
        <h2>Find the format that fits your story.</h2>
        <div className="template-names">
          {['Modern Professional', 'Minimal Clean', 'Corporate Executive', 'Creative Designer', 'Technical Developer', 'Elegant Professional'].map((x, i) => (
            <div key={x}>
              <span>0{i + 1}</span>
              <b>{x}</b>
            </div>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="cta-section">
        <div className="cta-card">
          <h2>Ready to tell your story?</h2>
          <p>Join thousands of professionals crafting resumes that get noticed.</p>
          <Link className="btn" to="/register">
            Start Building Free <ArrowRight size={17} />
          </Link>
        </div>
      </section>

      <footer>
        <span>© 2026 Resume Studio · Crafted with care</span>
        <span>Build Your Future With AI.</span>
      </footer>
    </div>
  );
}

function Feature({ icon: Icon, title, text }) {
  return (
    <div className="feature-card">
      <div className="feature-icon-wrap"><Icon size={22} /></div>
      <h3>{title}</h3>
      <p>{text}</p>
    </div>
  );
}

function Step({ n, icon: Icon, title, text }) {
  return (
    <div className="step-card">
      <div className="step-num">{n}</div>
      <div className="step-icon"><Icon size={20} /></div>
      <h3>{title}</h3>
      <p>{text}</p>
    </div>
  );
}
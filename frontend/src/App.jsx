import { useEffect, useMemo, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import {
  ArrowDownRight, ArrowRight, ArrowUpRight, BookOpen, BriefcaseBusiness,
  Check, ChevronDown, Command, Compass, GraduationCap, Heart, Languages,
  Leaf, Menu, Moon, Search, ShieldCheck, Sparkles, Sun, X, SlidersHorizontal,
  ExternalLink, Activity, Globe2, Quote, CircleHelp, RotateCcw
} from "lucide-react";

const examples = [
  "I need a scholarship for my college studies",
  "Engineering scholarship for girls",
  "Find skill training and certification programmes",
  "I want career guidance and job opportunities"
];
const categories = ["All", "Scholarships", "Jobs & Careers", "Skills & Training", "Public Opportunities"];
const educationLevels = ["All", "School", "Diploma", "Undergraduate", "Postgraduate"];
const languageNames = ["Auto-detect", "English", "অসমীয়া", "বাংলা", "बड़ो", "डोगरी", "ગુજરાતી", "हिन्दी", "ಕನ್ನಡ", "ಕಶ್ಮೀರಿ", "कोंकणी", "मैथिली", "മലയാളം", "মণিপুরী", "मराठी", "नेपाली", "ଓଡ଼ିଆ", "ਪੰਜਾਬੀ", "संस्कृत", "संताली", "سنڌي", "தமிழ்", "తెలుగు", "اردو"];

function IconButton({ label, onClick, children, className = "" }) {
  return <button className={`icon-button ${className}`} aria-label={label} title={label} onClick={onClick}>{children}</button>;
}

function Logo({ compact = false }) {
  return <a className="brand" href="#top" aria-label="SARVASHREST AI home">
    <span className="brand-mark"><span/><span/><span/></span>
    {!compact && <span className="brand-name">sarvashrest<span>ai</span></span>}
  </a>;
}

function ResultCard({ item, index, saved, onSave, mode }) {
  return <motion.article className="result-card" layout initial={{ opacity: 0, y: 18 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: index * .055, duration: .38 }}>
    <div className="result-topline">
      <span className="eyebrow">{item.category}</span>
      <button className={`save-button ${saved ? "is-saved" : ""}`} onClick={() => onSave(item.id)} aria-label={saved ? "Remove saved item" : "Save item"}><Heart size={16} fill={saved ? "currentColor" : "none"}/></button>
    </div>
    <h3>{item.title}</h3>
    <p className="result-summary">{item.summary}</p>
    <div className="eligibility">
      <span className="mini-label">GOOD TO KNOW</span>
      {item.eligibility?.slice(0, 2).map((line, i) => <p key={i}><Check size={14}/>{line}</p>)}
    </div>
    <div className="result-foot">
      <div className="match-info"><span className="match-dot"/><span>{item.match_label || "Saved opportunity"}</span>{mode === "param2" && typeof item.score === "number" && <span className="score" title="Raw cosine similarity; not a probability or eligibility score">{item.score.toFixed(3)} cosine</span>}{mode === "demo" && <span className="score">sample match</span>}</div>
      <a className="text-link" href={item.source_url} target="_blank" rel="noreferrer">Official source <ExternalLink size={13}/></a>
    </div>
    <div className="source-note">{item.source_name} · {item.source_type}</div>
  </motion.article>;
}

function Landing({ onExplore, mode }) {
  return <main id="top">
    <section className="hero-shell">
      <div className="hero-orb orb-one"/><div className="hero-orb orb-two"/><div className="hero-orb orb-three"/>
      <div className="hero-grid">
        <motion.div className="hero-copy" initial={{ opacity: 0, y: 22 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: .7 }}>
          <div className="kicker"><span className="kicker-dot"/> A new way to find what matters</div>
          <h1>Ask in your<br/><em>language.</em><br/>Find your way.</h1>
          <p className="hero-sub">India is full of opportunities. Finding the right one shouldn't depend on the language you speak.</p>
          <div className="hero-actions">
            <button className="primary-button" onClick={onExplore}>Explore Sarvashrest <ArrowUpRight size={17}/></button>
            <a className="quiet-link" href="#how-it-works">See how it works <ArrowDownRight size={15}/></a>
          </div>
          <div className="hero-proof"><span className="proof-icon"><Languages size={17}/></span><span>22 Indian languages + English</span><i/> <span>One meaning-first search</span></div>
        </motion.div>
        <motion.div className="hero-art" initial={{ opacity: 0, scale: .92, rotate: 2 }} animate={{ opacity: 1, scale: 1, rotate: 0 }} transition={{ duration: .9, delay: .12 }}>
          <div className="art-halo"/>
          <div className="language-orbit orbit-a"><span>नमस्ते</span></div>
          <div className="language-orbit orbit-b"><span>வணக்கம்</span></div>
          <div className="language-orbit orbit-c"><span>నమస్కారం</span></div>
          <div className="language-orbit orbit-d"><span>নমস্কার</span></div>
          <div className="glass-core">
            <div className="core-spark"><Sparkles size={21}/></div>
            <div className="core-lines"><span/><span/><span/><span/></div>
            <strong>Meaning<br/>connects us.</strong>
            <small>PARAM 2 EMBEDDING</small>
          </div>
          <div className="floating-note note-top"><span className="note-icon"><Globe2 size={15}/></span><span><b>Cross-language</b><small>One query, many sources</small></span></div>
          <div className="floating-note note-bottom"><span className="note-icon green"><ShieldCheck size={15}/></span><span><b>Source-first results</b><small>Verified links, clear context</small></span></div>
        </motion.div>
      </div>
      <div className="hero-bottom"><span>BUILT FOR BHARAT</span><span className="scroll-cue">SCROLL TO EXPLORE <span/></span><span>POWERED BY BHARATGEN</span></div>
    </section>

    <section className="intro-section section-wrap" id="how-it-works">
      <div className="section-heading">
        <span className="eyebrow">A LITTLE MORE HUMAN</span>
        <h2>Good opportunities.<br/><em>Less getting lost.</em></h2>
      </div>
      <p className="intro-text">Ask naturally, in a language that feels like home. SARVASHREST finds relevant public opportunities by meaning — not just matching the exact words you typed.</p>
      <div className="steps-grid">
        {[
          {n:"01",icon:<Languages/>,title:"Say it your way",body:"Write a question in your language. No need to translate or learn special search terms."},
          {n:"02",icon:<Sparkles/>,title:"Meaning travels",body:"Param 2 Embedding maps your query and the catalogue into a shared semantic space."},
          {n:"03",icon:<Compass/>,title:"Find a clear path",body:"Explore relevant opportunities with eligibility notes and links to their official sources."}
        ].map(step=><motion.div className="step-card" key={step.n} whileHover={{ y:-6 }} transition={{ type:"spring", stiffness:260, damping:20 }}>
          <span className="step-number">{step.n}</span><span className="step-icon">{step.icon}</span><h3>{step.title}</h3><p>{step.body}</p>
        </motion.div>)}
      </div>
    </section>

    <section className="language-section">
      <div className="section-wrap language-inner">
        <div><span className="eyebrow">MADE FOR INDIA'S VOICES</span><h2>Many scripts.<br/><em>One shared meaning.</em></h2><p>Search across the 22 scheduled Indian languages and English supported by Param 2 Embedding. Coverage does not mean identical performance in every language.</p></div>
        <div className="language-cloud">
          {["हिन्दी","বাংলা","తెలుగు","मराठी","தமிழ்","ગુજરાતી","ಕನ್ನಡ","മലയാളം","ଓଡ଼ିଆ","ਪੰਜਾਬੀ","অসমীয়া","اردو","English","संस्कृत","बड़ो","डोगरी","कोंकणी","मैथिली","नेपाली","संताली","سنڌي","کٲشُر","মণিপুরী"].map((word,i)=><motion.span key={word} className={`lang-pill pill-${i%4}`} whileHover={{ scale:1.08, y:-3 }}>{word}</motion.span>)}
        </div>
      </div>
    </section>

    <section className="closing-cta section-wrap">
      <div className="cta-panel"><div className="cta-decoration"/><span className="eyebrow">YOUR NEXT STEP STARTS HERE</span><h2>There's a world of<br/><em>possibility waiting.</em></h2><p>Let's make it easier to find.</p><button className="primary-button" onClick={onExplore}>Start exploring <ArrowUpRight size={17}/></button></div>
    </section>
  </main>;
}

function SearchApp({ onHome, theme, onTheme, mode, onMode }) {
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState("All");
  const [education, setEducation] = useState("All");
  const [language, setLanguage] = useState("Auto-detect");
  const [results, setResults] = useState([]);
  const [catalogue, setCatalogue] = useState([]);
  const [searched, setSearched] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [apiMode, setApiMode] = useState("checking");
  const [saved, setSaved] = useState(() => JSON.parse(localStorage.getItem("sarva-saved") || "[]"));
  const [showFilters, setShowFilters] = useState(false);
  const [view, setView] = useState("search");

  useEffect(() => {
    fetch("/api/health").then(r=>r.json()).then(d=>setApiMode(d.mode || "demo")).catch(()=>setApiMode("offline"));
    fetch("/api/catalogue").then(r=>r.json()).then(d=>setCatalogue(d.records || [])).catch(()=>setCatalogue([]));
  }, []);

  useEffect(() => localStorage.setItem("sarva-saved", JSON.stringify(saved)), [saved]);
  const toggleSave = id => setSaved(current => current.includes(id) ? current.filter(x=>x!==id) : [...current,id]);

  async function runSearch(value = query) {
    const clean = value.trim();
    if (clean.length < 2) { setError("Add a little more detail so we can find a meaningful match."); return; }
    setQuery(clean); setLoading(true); setError(""); setSearched(true); setView("search");
    try {
      const response = await fetch("/api/search", {
        method:"POST", headers:{"Content-Type":"application/json"},
        body:JSON.stringify({query:clean,category,education,language,limit:8})
      });
      const payload = await response.json();
      if (!response.ok) throw new Error(payload.detail || "Search could not be completed.");
      setResults(payload.results || []); setApiMode(payload.mode || "demo");
    } catch (e) {
      setError(e.message || "We couldn't reach the search service. Please try again.");
      setResults([]);
    } finally { setLoading(false); }
  }

  const visibleSaved = useMemo(()=>catalogue.filter(item=>saved.includes(item.id)),[catalogue,saved]);

  return <div className="app-shell">
    <header className="app-header">
      <Logo/>
      <div className="app-nav"><button className={view==="search"?"nav-active":""} onClick={()=>setView("search")}>Discover</button><button className={view==="saved"?"nav-active":""} onClick={()=>setView("saved")}>Saved <span className="nav-count">{saved.length}</span></button></div>
      <div className="header-right"><span className={`mode-indicator ${apiMode}`}><i/>{apiMode==="param2"?"PARAM 2 LIVE":apiMode==="demo"?"SAMPLE MODE":apiMode==="offline"?"API OFFLINE":"CONNECTING"}</span><IconButton label="Toggle theme" onClick={onTheme}>{theme==="dark"?<Sun size={17}/>:<Moon size={17}/>}</IconButton><button className="home-link" onClick={onHome}>Home</button></div>
    </header>
    <div className="workspace">
      <aside className="side-rail">
        <div className="rail-label">YOUR SPACE</div>
        <button className={view==="search"?"rail-item active":"rail-item"} onClick={()=>setView("search")}><Compass size={17}/>Discover</button>
        <button className={view==="saved"?"rail-item active":"rail-item"} onClick={()=>setView("saved")}><Heart size={17}/>Saved items <span>{saved.length}</span></button>
        <div className="rail-divider"/>
        <div className="rail-label">EXPLORE BY</div>
        {categories.slice(1).map((c,i)=><button key={c} className="rail-item" onClick={()=>{setCategory(c);setView("search");}}>{[<GraduationCap size={17}/>,<BriefcaseBusiness size={17}/>,<BookOpen size={17}/>,<Globe2 size={17}/>][i]}{c}</button>)}
        <div className="rail-bottom"><div className="trust-card"><ShieldCheck size={18}/><b>Source-first by design</b><p>Every listing links back to its official source. Always verify current rules before applying.</p></div><span className="rail-caption">SARVASHREST AI · BETA</span></div>
      </aside>

      <section className="content-area">
        {view==="search" ? <>
          <div className="workspace-heading"><div><span className="eyebrow">YOUR NEXT POSSIBILITY</span><h1>What are you <em>looking for?</em></h1><p>Ask in your own words. We'll look across the catalogue by meaning.</p></div><div className="heading-flower"><span/><span/><span/><span/></div></div>
          <div className="search-panel">
            <div className="search-input-wrap"><Search size={20}/><textarea value={query} onChange={e=>setQuery(e.target.value)} onKeyDown={e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();runSearch();}}} placeholder="Tell us what you're hoping to find..." rows={2} maxLength={1500}/><span className="input-language"><Languages size={14}/>{language}</span></div>
            <div className="search-controls"><div className="search-left"><label className="select-wrap"><Languages size={15}/><select value={language} onChange={e=>setLanguage(e.target.value)}>{languageNames.map(l=><option key={l}>{l}</option>)}</select><ChevronDown size={13}/></label><button className="filter-toggle" onClick={()=>setShowFilters(!showFilters)}><SlidersHorizontal size={15}/> Filters <ChevronDown size={13}/></button></div><button className="search-submit" onClick={()=>runSearch()} disabled={loading}>{loading?<span className="spinner"/>:<Search size={16}/>}Find opportunities <ArrowRight size={15}/></button></div>
            <AnimatePresence>{showFilters&&<motion.div className="filter-row" initial={{height:0,opacity:0}} animate={{height:"auto",opacity:1}} exit={{height:0,opacity:0}}><label>Category<select value={category} onChange={e=>setCategory(e.target.value)}>{categories.map(c=><option key={c}>{c}</option>)}</select></label><label>Education level<select value={education} onChange={e=>setEducation(e.target.value)}>{educationLevels.map(c=><option key={c}>{c}</option>)}</select></label><button className="reset-filter" onClick={()=>{setCategory("All");setEducation("All");}}>Reset</button></motion.div>}</AnimatePresence>
          </div>
          {!searched&&!loading&&<div className="suggestions"><span className="mini-label">NOT SURE WHERE TO START?</span><div>{examples.map(example=><button key={example} onClick={()=>runSearch(example)}>{example}<ArrowUpRight size={13}/></button>)}</div></div>}
          {error&&<div className="error-banner"><CircleHelp size={17}/>{error}<button onClick={()=>runSearch()}><RotateCcw size={14}/> Retry</button></div>}
          {loading&&<div className="loading-state"><div className="loader-orbit"><span/><span/><span/></div><h3>Finding meaning across languages...</h3><p>Matching your question with relevant opportunities.</p></div>}
          {!loading&&searched&&<div className="results-section">
            <div className="results-heading"><div><span className="eyebrow">YOUR DISCOVERY</span><h2>{results.length? "A few paths worth exploring":"No close matches just yet"}</h2><p>{results.length? `We found ${results.length} catalogue matches for your question.`:"Try a broader phrase or remove a filter. We won't invent a result."}</p></div><span className="result-count">{results.length.toString().padStart(2,"0")} RESULTS</span></div>
            {apiMode==="demo"&&<div className="demo-notice"><Sparkles size={15}/> Sample experience: lexical matching is active. Connect the BharatGen event API to enable Param 2 semantic retrieval.</div>}
            {apiMode==="offline"&&<div className="demo-notice warning"><Activity size={15}/> Search service is offline. Start the FastAPI backend to continue.</div>}
            <div className="results-grid">{results.map((item,index)=><ResultCard key={item.id} item={item} index={index} saved={saved.includes(item.id)} onSave={toggleSave} mode={apiMode}/>)}</div>
            <p className="results-disclaimer">Information is a discovery aid, not an eligibility decision. Verify current details, dates and requirements with the official source.</p>
          </div>}
        </> : <div className="saved-view"><span className="eyebrow">KEPT CLOSE</span><h1>Your saved <em>possibilities.</em></h1><p>Your saved items stay on this device between visits.</p>{saved.length===0?<div className="empty-state"><Heart size={24}/><h3>Nothing saved yet</h3><p>Explore opportunities and tap the heart to keep one here.</p><button className="quiet-link" onClick={()=>setView("search")}>Back to discover <ArrowRight size={14}/></button></div>:<div className="results-grid">{visibleSaved.map((item,index)=><ResultCard key={item.id} item={item} index={index} saved={true} onSave={toggleSave} mode={apiMode}/>)}</div>}</div>}
      </section>
    </div>
    <footer className="app-footer"><span>© 2026 SARVASHREST AI</span><span>Meaning-first discovery · Powered by BharatGen Param 2</span><a href="https://bharatgen.com/models/text/param-2-embedding/" target="_blank" rel="noreferrer">About the model <ExternalLink size={12}/></a></footer>
  </div>;
}

export default function App() {
  const [theme,setTheme] = useState(()=>localStorage.getItem("sarva-theme") || "light");
  const [screen,setScreen] = useState("landing");
  useEffect(()=>{document.documentElement.dataset.theme=theme;localStorage.setItem("sarva-theme",theme);},[theme]);
  const toggleTheme=()=>setTheme(current=>current==="light"?"dark":"light");
  return <div className="site-root">
    {screen==="landing" ? <><header className="site-header"><Logo/><nav><a href="#how-it-works">How it works</a><a href="#top">Our approach</a><button className="nav-cta" onClick={()=>setScreen("app")}>Open the app <ArrowUpRight size={14}/></button><IconButton label="Toggle theme" onClick={toggleTheme}>{theme==="dark"?<Sun size={17}/>:<Moon size={17}/>}</IconButton></nav></header><Landing onExplore={()=>setScreen("app")} mode={theme}/><footer className="landing-footer"><Logo/><span>Thoughtfully made for India's many voices.</span><span>Powered by BharatGen Param 2 Embedding</span></footer></> : <SearchApp onHome={()=>setScreen("landing")} theme={theme} onTheme={toggleTheme}/>}
  </div>;
}

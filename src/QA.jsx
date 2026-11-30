import React, { useCallback, useEffect, useMemo, useState } from 'react';
import '@fontsource-variable/inter/index.css';
import qa from './data/qa.json';

const STORAGE_KEY = 'soutenance-fmfp-qa-v2';
const LEVELS = { critique: 'Prioritaire', probable: 'Probable', possible: 'Possible' };
const THEME_LABEL = Object.fromEntries(qa.themes.map((t) => [t.id, t.label]));
const ORDER = { critique: 0, probable: 1, possible: 2 };

function readState() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
    return { done: saved.done && typeof saved.done === 'object' ? saved.done : {} };
  } catch {
    return { done: {} };
  }
}

const normalize = (text) => text.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

function splitAnswer(text) {
  const match = text.match(/^(.+?[.!?])\s+(.*)$/s);
  return match ? { lead: match[1], rest: match[2] } : { lead: text, rest: '' };
}

function Answer({ item }) {
  const { lead, rest } = splitAnswer(item.answer);
  return (
    <div className="qa-answer-wrap">
      <section className="qa-block qa-lead">
        <h4>À dire en premier</h4>
        <p>{lead}</p>
      </section>
      {item.terms?.length > 0 && (
        <section className="qa-block qa-terms">
          <h4>Mots à comprendre</h4>
          <dl>
            {item.terms.map((key) => {
              const entry = qa.glossary[key];
              return (
                <div key={key}>
                  <dt>{entry.term}</dt>
                  <dd>{entry.def}<span className="qa-ex">Exemple: {entry.example}</span></dd>
                </div>
              );
            })}
          </dl>
        </section>
      )}
      {rest && (
        <section className="qa-block">
          <h4>Pour développer</h4>
          <p>{rest}</p>
        </section>
      )}
      {item.points?.length > 0 && (
        <section className="qa-block">
          <h4>Si le jury insiste</h4>
          <ul>{item.points.map((point) => <li key={point}>{point}</li>)}</ul>
        </section>
      )}
      <section className="qa-block qa-avoid">
        <h4>À éviter</h4>
        <p>{item.avoid}</p>
      </section>
    </div>
  );
}

function QuestionsTab({ done, toggleDone }) {
  const [level, setLevel] = useState('all');
  const [query, setQuery] = useState('');
  const [currentId, setCurrentId] = useState(qa.questions[0].id);
  const [detailOpen, setDetailOpen] = useState(false);
  const [collapsed, setCollapsed] = useState({});

  const filtering = level !== 'all' || query.trim() !== '';
  const visible = useMemo(() => {
    const needle = normalize(query.trim());
    return qa.questions.filter((item) => {
      if (level !== 'all' && item.level !== level) return false;
      if (!needle) return true;
      return normalize([item.q, item.short, item.answer, item.ref, ...(item.points || [])].join(' ')).includes(needle);
    });
  }, [level, query]);

  const index = visible.findIndex((item) => item.id === currentId);
  const current = index >= 0 ? visible[index] : visible[0];
  const levelCount = (key) => qa.questions.filter((item) => key === 'all' || item.level === key).length;

  const go = useCallback((step) => {
    if (!visible.length) return;
    const from = index >= 0 ? index : 0;
    const next = visible[Math.min(visible.length - 1, Math.max(0, from + step))];
    setCurrentId(next.id);
    setCollapsed((c) => ({ ...c, [next.theme]: false }));
  }, [visible, index]);

  useEffect(() => {
    const onKey = (event) => {
      if (event.target.closest?.('input, textarea, select')) return;
      if (event.key === 'ArrowRight' || event.key === 'ArrowDown' || event.key === 'j') { event.preventDefault(); go(1); }
      if (event.key === 'ArrowLeft' || event.key === 'ArrowUp' || event.key === 'k') { event.preventDefault(); go(-1); }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [go]);

  useEffect(() => {
    document.querySelector('.qa-item.active')?.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  }, [currentId]);

  const select = (id) => { setCurrentId(id); setDetailOpen(true); };

  return (
    <div className={`qa-split ${detailOpen ? 'show-detail' : ''}`}>
      <aside className="qa-list" aria-label="Liste des questions">
        <div className="qa-filters">
          <div className="qa-search">
            <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" /><path d="m16 16 4 4" /></svg>
            <input type="search" value={query} onChange={(e) => setQuery(e.target.value)} placeholder="Rechercher une question" aria-label="Rechercher" />
          </div>
          <div className="qa-seg" role="group" aria-label="Niveau">
            {[['all', 'Toutes'], ['critique', 'Prioritaires'], ['probable', 'Probables'], ['possible', 'Possibles']].map(([key, label]) => (
              <button key={key} type="button" className={level === key ? 'on' : ''} aria-pressed={level === key} onClick={() => setLevel(key)}>
                {label}<small>{levelCount(key)}</small>
              </button>
            ))}
          </div>
        </div>
        <div className="qa-items">
          {qa.themes.map((group) => {
            const items = visible.filter((item) => item.theme === group.id);
            if (!items.length) return null;
            const total = qa.questions.filter((item) => item.theme === group.id).length;
            const finished = qa.questions.filter((item) => item.theme === group.id && done[item.id]).length;
            const open = filtering || !collapsed[group.id];
            return (
              <section key={group.id} className={`qa-group ${open ? 'open' : ''}`}>
                <button type="button" className="qa-group-head" aria-expanded={open} onClick={() => setCollapsed((c) => ({ ...c, [group.id]: open }))}>
                  <span>{group.label}</span>
                  <small>{finished}/{total}</small>
                  <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>
                </button>
                <div className="qa-group-body"><ul>
                  {items.map((item) => (
                    <li key={item.id}>
                      <button
                        type="button"
                        className={`qa-item ${current?.id === item.id ? 'active' : ''} ${done[item.id] ? 'done' : ''}`}
                        onClick={() => select(item.id)}
                        title={item.q}
                        aria-current={current?.id === item.id ? 'true' : undefined}
                      >
                        <span className="qa-check" aria-label={done[item.id] ? 'Maîtrisée' : 'À travailler'}>
                          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 12.5 4 4 8-9" /></svg>
                        </span>
                        <span className="qa-item-text">{item.short}</span>
                        {item.level === 'critique' && <span className="qa-tag">Prioritaire</span>}
                      </button>
                    </li>
                  ))}
                </ul></div>
              </section>
            );
          })}
          {!visible.length && <p className="qa-empty">Aucune question ne correspond.</p>}
        </div>
      </aside>

      <section className="qa-detail" aria-live="polite">
        {current ? (
          <>
            <button type="button" className="qa-mobile-back" onClick={() => setDetailOpen(false)}>← Liste des questions</button>
            <div className="qa-content" key={current.id}>
              <div className="qa-meta">
                <span className={`qa-badge lv-${current.level}`}>{LEVELS[current.level]}</span>
                <span>{THEME_LABEL[current.theme]}</span>
                <span className="qa-ref">Mémoire: {current.ref}</span>
              </div>
              <h2 className="qa-question">{current.q}</h2>
              <Answer item={current} />
            </div>
            <div className="qa-nav">
              <button type="button" onClick={() => go(-1)} disabled={index <= 0}>← Précédente</button>
              <button type="button" className={`qa-master ${done[current.id] ? 'on' : ''}`} onClick={() => toggleDone(current.id)}>
                {done[current.id] ? '✓ Maîtrisée' : 'Marquer comme maîtrisée'}
              </button>
              <button type="button" onClick={() => go(1)} disabled={index >= visible.length - 1}>Suivante →</button>
            </div>
            <p className="qa-hint">Astuce: les flèches du clavier changent de question.</p>
          </>
        ) : (
          <p className="qa-empty">Choisissez une question.</p>
        )}
      </section>
    </div>
  );
}

function shuffle(items) {
  const copy = [...items];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function buildDeck(done, onlyPriority) {
  const pool = qa.questions.filter((item) => !done[item.id] && (!onlyPriority || item.level === 'critique'));
  return shuffle(pool).sort((a, b) => ORDER[a.level] - ORDER[b.level]);
}

function SimulationTab({ done, setMastered }) {
  const [onlyPriority, setOnlyPriority] = useState(true);
  const [deck, setDeck] = useState(() => buildDeck(done, true));
  const [position, setPosition] = useState(0);
  const [shown, setShown] = useState(false);

  const restart = (priority) => { setOnlyPriority(priority); setDeck(buildDeck(done, priority)); setPosition(0); setShown(false); };
  const card = deck[position];
  const advance = (mastered) => {
    if (mastered) setMastered(card.id, true);
    setShown(false);
    setPosition((value) => value + 1);
  };

  return (
    <div className="qa-sim">
      <div className="qa-sim-top">
        <label className="qa-switch">
          <input type="checkbox" checked={onlyPriority} onChange={(e) => restart(e.target.checked)} />
          <span>Seulement les questions prioritaires</span>
        </label>
        <span className="qa-count">{card ? `Question ${position + 1} sur ${deck.length}` : 'Terminé'}</span>
      </div>
      {card ? (
        <div className="qa-sim-card" key={card.id}>
          <div className="qa-meta"><span className={`qa-badge lv-${card.level}`}>{LEVELS[card.level]}</span><span>{THEME_LABEL[card.theme]}</span></div>
          <h2 className="qa-question big">{card.q}</h2>
          {!shown ? (
            <>
              <p className="qa-sim-prompt">Répondez à voix haute comme devant le jury, puis comparez.</p>
              <button type="button" className="qa-primary" onClick={() => setShown(true)}>Voir la réponse conseillée</button>
            </>
          ) : (
            <div className="qa-reveal">
              <Answer item={card} />
              <div className="qa-nav">
                <button type="button" onClick={() => advance(false)}>À revoir plus tard</button>
                <button type="button" className="qa-primary" onClick={() => advance(true)}>Je maîtrise, suivante →</button>
              </div>
            </div>
          )}
        </div>
      ) : (
        <div className="qa-sim-card center">
          <h2 className="qa-question">{deck.length ? 'Série terminée' : 'Rien à réviser ici'}</h2>
          <p className="qa-sim-prompt">{deck.length ? 'Vous avez fait le tour de cette série.' : 'Toutes ces questions sont marquées comme maîtrisées.'}</p>
          <button type="button" className="qa-primary" onClick={() => restart(onlyPriority)}>Recommencer</button>
        </div>
      )}
    </div>
  );
}

function GuideTab() {
  return (
    <div className="qa-guide">
      <h2>Comment répondre en trois temps</h2>
      <div className="qa-steps">
        {qa.method.map((step) => (
          <article key={step.title}><h3>{step.title}</h3><p>{step.text}</p></article>
        ))}
      </div>
      <h2>Chiffres à connaître par cœur</h2>
      <dl className="qa-figures">
        {qa.figures.map(([value, label]) => <div key={value}><dt>{value}</dt><dd>{label}</dd></div>)}
      </dl>
      <h2>Incohérences du mémoire que le jury peut relever</h2>
      <ol className="qa-fixes">
        {qa.contradictions.map((item) => (
          <li key={item.issue}>
            <p>{item.issue}</p>
            <p className="qa-say"><b>Que dire:</b> {item.say}</p>
          </li>
        ))}
      </ol>
    </div>
  );
}

const TABS = [
  ['questions', 'Questions et réponses'],
  ['simulation', 'Simulation'],
  ['guide', 'Chiffres et pièges'],
];

export default function QA() {
  const [state, setState] = useState(readState);
  const [tab, setTab] = useState('questions');

  useEffect(() => {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch { /* stockage indisponible */ }
  }, [state]);

  const setMastered = (id, value) => setState((c) => ({ ...c, done: { ...c.done, [id]: value } }));
  const toggleDone = (id) => setState((c) => ({ ...c, done: { ...c.done, [id]: !c.done[id] } }));
  const total = qa.questions.length;
  const count = qa.questions.filter((item) => state.done[item.id]).length;

  return (
    <div className="qa-page">
      <header className="qa-top">
        <a className="qa-back" href="#/" aria-label="Retour aux diapositives">← Diapositives</a>
        <h1>Questions du jury</h1>
        <nav className="qa-tabs" role="tablist" aria-label="Sections">
          {TABS.map(([id, label]) => (
            <button key={id} type="button" role="tab" aria-selected={tab === id} className={tab === id ? 'on' : ''} onClick={() => setTab(id)}>{label}</button>
          ))}
        </nav>
        <div className="qa-progress" title="Questions maîtrisées">
          <span>{count} / {total}</span>
          <i><b style={{ width: `${(count / total) * 100}%` }} /></i>
        </div>
      </header>
      <main className="qa-main" key={tab}>
        {tab === 'questions' && <QuestionsTab done={state.done} toggleDone={toggleDone} />}
        {tab === 'simulation' && <SimulationTab done={state.done} setMastered={setMastered} />}
        {tab === 'guide' && <GuideTab />}
      </main>
    </div>
  );
}

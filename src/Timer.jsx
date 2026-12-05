import React, { useCallback, useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';

const clock = (seconds) => {
  const safe = Math.max(0, Math.round(seconds));
  const h = Math.floor(safe / 3600);
  const m = Math.floor((safe % 3600) / 60);
  const s = safe % 60;
  return h > 0
    ? `${h}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`
    : `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
};

// The widget has to stay usable above a native modal <dialog>, which makes everything
// outside of it inert. We therefore render it inside the most recently opened modal
// (or in <body> when none is open).
function useModalHost() {
  const [host, setHost] = useState(() => document.body);
  const stack = useRef([]);

  useEffect(() => {
    const update = () => {
      let modals;
      try {
        modals = [...document.querySelectorAll('dialog:modal')];
      } catch {
        modals = [...document.querySelectorAll('dialog[open]')];
      }
      stack.current = [
        ...stack.current.filter((dialog) => modals.includes(dialog)),
        ...modals.filter((dialog) => !stack.current.includes(dialog)),
      ];
      setHost(stack.current[stack.current.length - 1] || document.body);
    };
    update();
    const observer = new MutationObserver(update);
    observer.observe(document.body, { subtree: true, childList: true, attributes: true, attributeFilter: ['open'] });
    return () => observer.disconnect();
  }, []);

  return host;
}

export default function Timer() {
  const host = useModalHost();
  const [elapsed, setElapsed] = useState(0);
  const [running, setRunning] = useState(false);
  const [pos, setPos] = useState(null);
  const startedAt = useRef(0);
  const base = useRef(0);
  const widget = useRef(null);

  useEffect(() => {
    if (!running) return undefined;
    const id = window.setInterval(() => {
      setElapsed(base.current + (Date.now() - startedAt.current) / 1000);
    }, 200);
    return () => window.clearInterval(id);
  }, [running]);

  const toggle = () => {
    if (running) {
      base.current += (Date.now() - startedAt.current) / 1000;
      setElapsed(base.current);
      setRunning(false);
    } else {
      startedAt.current = Date.now();
      setRunning(true);
    }
  };
  const reset = () => {
    base.current = 0;
    startedAt.current = Date.now();
    setElapsed(0);
  };

  const drag = useCallback((event) => {
    if (event.button !== 0 || event.target.closest('button')) return;
    const box = widget.current.getBoundingClientRect();
    const dx = event.clientX - box.left;
    const dy = event.clientY - box.top;
    const move = (e) => setPos({
      x: Math.min(window.innerWidth - 60, Math.max(0, e.clientX - dx)),
      y: Math.min(window.innerHeight - 40, Math.max(0, e.clientY - dy)),
    });
    const up = () => { window.removeEventListener('pointermove', move); window.removeEventListener('pointerup', up); };
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', up);
  }, []);

  return createPortal(
    <div
      ref={widget}
      className="chrono"
      data-running={running}
      style={pos ? { left: pos.x, top: pos.y, right: 'auto' } : undefined}
      role="group"
      aria-label="Chronomètre"
      onPointerDown={drag}
      onKeyDown={(event) => event.stopPropagation()}
    >
      <span className="chrono-time" role="timer" aria-live="off">{clock(elapsed)}</span>
      <button type="button" onClick={toggle} aria-label={running ? 'Mettre en pause' : 'Démarrer'} title={running ? 'Pause' : 'Démarrer'}>
        <svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor">
          {running ? <path d="M8 5h3v14H8zM13 5h3v14h-3z" /> : <path d="m8 5 11 7-11 7z" />}
        </svg>
      </button>
      <button type="button" onClick={reset} disabled={elapsed === 0 && !running} aria-label="Remettre à zéro" title="Remettre à zéro">
        <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M4 12a8 8 0 1 0 2.6-5.9" /><path d="M4 4v5h5" /></svg>
      </button>
    </div>,
    host,
  );
}

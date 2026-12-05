import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import App from './App.jsx';
import QA from './QA.jsx';
import Timer from './Timer.jsx';
import './legacy-slides.css';
import './styles.css';
import './qa.css';
import './timer.css';

const QA_HASH = '#/questions';

function Root() {
  const [page, setPage] = useState(() => (window.location.hash === QA_HASH ? 'qa' : 'deck'));
  useEffect(() => {
    const sync = () => {
      setPage(window.location.hash === QA_HASH ? 'qa' : 'deck');
      if (window.location.hash === QA_HASH) window.scrollTo(0, 0);
    };
    window.addEventListener('hashchange', sync);
    return () => window.removeEventListener('hashchange', sync);
  }, []);
  return <>{page === 'qa' ? <QA /> : <App />}<Timer /></>;
}

createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <Root />
  </React.StrictMode>,
);

if ('serviceWorker' in navigator && import.meta.env.PROD) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register(`${import.meta.env.BASE_URL}service-worker.js`).catch(() => {});
  });
}

import { useEffect, useRef, useState } from 'react';
import Icon from './Icon.jsx';

export default function TokenLabel({ htmlFor }) {
  const [mode, setMode] = useState(null);
  const help = useRef(null);
  const trigger = useRef(null);
  const panelId = `${htmlFor}-instructions`;

  function open(nextMode) {
    const { top, bottom } = trigger.current.getBoundingClientRect();
    const below = window.innerHeight - bottom;
    help.current.dataset.side = top > below ? 'above' : 'below';
    help.current.style.setProperty('--guide-space', `${Math.max(top, below) - 12}px`);
    setMode(nextMode);
  }

  useEffect(() => {
    if (!mode) return undefined;
    const dismiss = (event) => {
      if (!help.current?.contains(event.target)) setMode(null);
    };
    const escape = (event) => {
      if (event.key !== 'Escape') return;
      if (help.current?.contains(document.activeElement)) trigger.current.focus();
      setMode(null);
    };
    document.addEventListener('pointerdown', dismiss);
    document.addEventListener('focusin', dismiss);
    document.addEventListener('keydown', escape);
    return () => {
      document.removeEventListener('pointerdown', dismiss);
      document.removeEventListener('focusin', dismiss);
      document.removeEventListener('keydown', escape);
    };
  }, [mode]);

  return (
    <div className="token-label">
      <label htmlFor={htmlFor}>Personal Access Token</label>
      <div ref={help} className="token-help"
        onPointerEnter={(event) => {
          if (event.pointerType === 'mouse' && !mode) open('hover');
        }}
        onPointerLeave={() => {
          if (mode === 'hover') setMode(null);
        }}>
        <button type="button" ref={trigger} className="token-info"
          aria-label="How to generate a GitHub personal access token"
          aria-controls={panelId} aria-expanded={Boolean(mode)}
          onClick={() => mode === 'pinned' ? setMode(null) : open('pinned')}>
          <Icon name="info" size={17} />
        </button>
        <div id={panelId} hidden={!mode} className="token-guide">
          <strong>Generate a GitHub token</strong>
          <ol>
            <li><a href="https://github.com/settings/personal-access-tokens/new"
              target="_blank" rel="noopener noreferrer">Open GitHub’s fine-grained token form
              <Icon name="external" size={14} /></a> and sign in if prompted.</li>
            <li>Name the token and choose a short expiration.</li>
            <li>Keep <strong>Public repositories</strong> selected. Read-only access is included.</li>
            <li>Select <strong>Generate token</strong>, then copy and paste it into this field.</li>
          </ol>
        </div>
      </div>
    </div>
  );
}

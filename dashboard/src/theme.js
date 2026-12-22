// Chart colours for light and dark mode. Chart.js draws on a canvas, so it cannot read
// CSS variables; the same values are mirrored in styles.css for the page itself.
// Series colours follow a fixed categorical order (never cycled); the classification
// markers use the reserved status colours together with a marker shape, so colour is
// never the only cue (NFR-10).
import { useEffect, useState } from 'react';

const LIGHT = {
  surface: '#ffffff',
  ink: '#1d1c1a',
  inkSecondary: '#494944',
  muted: '#696962',
  grid: '#eaeae6',
  axis: '#cecec8',
  series: ['#dc501e', '#3665bc', '#14806d', '#9866b5'],
  good: '#13754e',
  critical: '#ba303a',
  zone: 'rgba(208, 59, 59, 0.12)',
};

const DARK = {
  surface: '#1e1e1c',
  ink: '#f6f5f1',
  inkSecondary: '#d4d3cc',
  muted: '#aeaea6',
  grid: '#373734',
  axis: '#52524d',
  series: ['#ff8755', '#88abff', '#5ed0bb', '#ce94f5'],
  good: '#6fd5ac',
  critical: '#ff9296',
  zone: 'rgba(208, 59, 59, 0.22)',
};

const QUERY = '(prefers-color-scheme: dark)';

function dark() {
  return typeof window !== 'undefined' && window.matchMedia
    && window.matchMedia(QUERY).matches;
}

/** Return the chart colours for the current colour scheme, following its changes. */
export function useTheme() {
  const [isDark, setDark] = useState(dark);
  useEffect(() => {
    if (!window.matchMedia) return undefined;
    const media = window.matchMedia(QUERY);
    const update = () => setDark(media.matches);
    media.addEventListener('change', update);
    return () => media.removeEventListener('change', update);
  }, []);
  return isDark ? DARK : LIGHT;
}

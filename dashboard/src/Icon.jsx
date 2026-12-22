// Decorative line icons. The adjacent label supplies the accessible name.
const paths = {
  info: 'M2 12a10 10 0 1 0 20 0 10 10 0 1 0-20 0M12 11v5m0-9v.3',
  new: 'M12 5v14M5 12h14',
  compare: 'M7 3v18M3 7l4-4 4 4M17 21V3m-4 14 4 4 4-4',
  overview: 'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
  trends: 'M3 4v16h18M6 14l5-5 4 3 6-7',
  risk: 'M4 20h16q2 0 1-2L13.5 4q-1.5-2-3 0L3 18q-1 2 1 2ZM12 9v4m0 3v.1',
  commits: 'M3 12h5m8 0h5M8 12a4 4 0 1 0 8 0 4 4 0 1 0-8 0',
  export: 'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
  repo: 'M5 19V5a2 2 0 0 1 2-2h12v14H7a2 2 0 0 0 0 4h12v-4M9 7h6',
  key: 'M14 14a6 6 0 1 0-4-4l-7 7v4h4v-3h3v-2zM16 8h.1',
  interval: 'M3 8h4m4 0h10M3 16h10m4 0h4M7 8a2 2 0 1 0 4 0 2 2 0 1 0-4 0M13 16a2 2 0 1 0 4 0 2 2 0 1 0-4 0',
  arrow: 'M4 12h16m-6-6 6 6-6 6',
  history: 'M3 4v6h6M3 10a9 9 0 1 1 1 7M12 7v5l3 2',
  csv: 'M3 4h18v16H3zM3 9h18M3 14h18M9 9v11',
  report: 'M5 3h9l5 5v13H5zM14 3v6h5M9 13h6m-6 4h4',
  external: 'M13 4h7v7m0-7L9 15m1-10H4v15h15v-6',
  branch: 'M6 3v12m0 0a3 3 0 1 0 .01 0M18 9a3 3 0 1 0-.01 0M18 9q0 8-9 9',
  reset: 'M3 4v6h6M3 10a9 9 0 1 1 1 7',
  clock: 'M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M12 7v5l3 2',
};

export default function Icon({ name, size = 18 }) {
  return (
    <svg aria-hidden="true" width={size} height={size} viewBox="0 0 24 24" fill="none"
      stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
      <path d={paths[name]} />
    </svg>
  );
}

export function ArcMark() {
  return (
    <svg className="brand-mark" aria-hidden="true" width="32" height="32" viewBox="0 0 32 32" fill="none">
      <path d="M1 29A28 28 0 0 1 29 1v6A22 22 0 0 0 7 29Zm9 0A19 19 0 0 1 29 10v6A13 13 0 0 0 16 29Z" fill="currentColor" />
      <circle cx="24" cy="24" r="5" fill="currentColor" />
    </svg>
  );
}

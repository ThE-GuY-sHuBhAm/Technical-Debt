// A decorative branching motif, separate from the data charts.
export default function HistoryArt() {
  return (
    <svg className="history-art" viewBox="0 0 440 144" fill="none" aria-hidden="true">
      <defs>
        <pattern id="dots" width="13" height="13" patternUnits="userSpaceOnUse">
          <circle cx="1" cy="1" r=".85" fill="currentColor" opacity=".21" />
        </pattern>
        <linearGradient id="ribbon">
          <stop stopColor="currentColor" stopOpacity="0" />
          <stop offset=".38" stopColor="currentColor" stopOpacity=".45" />
          <stop offset=".8" stopColor="currentColor" />
          <stop offset="1" stopColor="currentColor" stopOpacity="0" />
        </linearGradient>
      </defs>
      <path fill="url(#dots)" d="M28 9h403v129H28z" />
      <g stroke="url(#ribbon)" strokeWidth="1.25">
        {Array.from({ length: 22 }, (_, i) => (
          <path key={i} d={`M0 ${104 - i * 2.8} C110 ${104 - i * 2.8} 101 ${12 + i * 5} 192 ${12 + i * 5}
            S288 ${129 - i * 5.2} 365 ${129 - i * 5.2} H440`} />
        ))}
      </g>
      <path stroke="currentColor" strokeWidth="2" d="M64 74h54C209 74 206 108 255 108S312 35 373 35h31" />
      {[ [64, 74], [118, 74], [255, 108], [373, 35] ].map(([x, y]) => (
        <circle key={x} cx={x} cy={y} r="5" fill="var(--page)" stroke="currentColor" strokeWidth="2.5" />
      ))}
    </svg>
  );
}

// Home / Input view (SRS 4.1; FR-01, FR-02, FR-04, FR-08, FR-22): the URL form and the
// repositories already analysed. The URL field has focus on load, Submit stays disabled
// until a URL is entered, and errors appear inline without a page reload.
import { useState } from 'react';
import { api } from '../api.js';
import Icon from '../Icon.jsx';
import TokenLabel from '../TokenLabel.jsx';
import HistoryArt from '../HistoryArt.jsx';
import { ErrorPanel, Loaded, useLoad } from '../common.jsx';
import { utcDate } from '../format.js';
import { href, Link, navigate } from '../router.jsx';

export default function Home() {
  const [url, setUrl] = useState('');
  const [token, setToken] = useState('');
  const [sampling, setSampling] = useState('2');
  const [refresh, setRefresh] = useState(false);
  const [error, setError] = useState(null);
  const [busy, setBusy] = useState(false);
  const history = useLoad(() => api.repositories(), []);

  const submit = async (event) => {
    event.preventDefault();
    setError(null);
    setBusy(true);
    try {
      const body = { url: url.trim(), sampling_n: Number(sampling), refresh };
      if (token.trim()) body.token = token.trim();
      const answer = await api.submit(body);
      setToken(''); // the token is used for this request only (FR-04)
      navigate(answer.cached ? href('/overview', { repo: answer.repository_id })
        : href('/progress', { repo: answer.repository_id }));
    } catch (failure) {
      setError(failure);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="stack home">
      <header className="analysis-intro">
        <div>
          <h1>Analyse a repository</h1>
          <p>Track technical debt across Python commits using complexity, maintainability and code smell metrics.</p>
        </div>
        <HistoryArt />
      </header>
      <section className="panel submission" aria-label="Repository submission">
        <form className="submission-form" onSubmit={submit} noValidate>
          <div className="field">
            <label htmlFor="url">GitHub Repository URL</label>
            <div className="input-wrap">
              <Icon name="repo" size={20} />
              <input id="url" name="url" type="url" autoFocus autoComplete="off" spellCheck="false"
                placeholder="https://github.com/owner/repository" value={url}
                onChange={(event) => setUrl(event.target.value)} aria-describedby="url-help" />
            </div>
            <span id="url-help" className="hint">Use the root URL of a public GitHub repository.</span>
          </div>

          <div className="analysis-options">
            <div className="field">
              <TokenLabel htmlFor="token" />
              <div className="input-wrap">
                <Icon name="key" />
                <input id="token" name="token" type="password" autoComplete="off" value={token}
                  placeholder="GitHub token" onChange={(event) => setToken(event.target.value)} aria-describedby="token-help" />
              </div>
              <span id="token-help" className="hint">
                Raises GitHub’s rate limit. Used only for this request and never stored.
              </span>
            </div>

            <div className="field">
              <label htmlFor="sampling">Sampling interval N</label>
              <div className="input-wrap">
                <Icon name="interval" />
                <input id="sampling" name="sampling" type="number" min="1" step="1" value={sampling}
                  onChange={(event) => setSampling(event.target.value)} aria-describedby="sampling-help" />
              </div>
              <span id="sampling-help" className="hint">
                Above 100 commits, analyse every Nth commit and the latest one.
              </span>
            </div>
          </div>

          <div className="submit-row">
            <label className="check">
              <input type="checkbox" checked={refresh}
                onChange={(event) => setRefresh(event.target.checked)} />
              Run a fresh analysis even if results are saved
            </label>

            <div className="actions">
              <button type="submit" disabled={!url.trim() || busy}>
                {busy ? 'Checking…' : 'Analyse'}<Icon name="arrow" />
              </button>
            </div>
          </div>
        </form>
        <ErrorPanel error={error} />
      </section>

      <section className="history">
        <div className="history-heading"><Icon name="history" size={21} /><h2>Analysed repositories</h2>
          {history.data && <span className="history-count">{history.data.length}</span>}
        </div>
        <Loaded state={history} what="the analysis history">
          {(rows) => (rows.length === 0 ? (
            <div className="empty-history">
              <Icon name="branch" size={27} />
              <div><strong>No analyses yet</strong><p>Repositories you analyse will appear here.</p></div>
            </div>
          ) : (
            <div className="table-wrap">
              <table>
                <thead>
                  <tr>
                    <th scope="col">Repository</th><th scope="col">Status</th>
                    <th scope="col" className="num">Commits analysed</th>
                    <th scope="col">Last completed</th><th scope="col"><span className="sr-only">Open</span></th>
                  </tr>
                </thead>
                <tbody>
                  {rows.map((row) => (
                    <tr key={row.repository_id}>
                      <td><span className="repo-label"><Icon name="repo" />{row.owner}/{row.name}</span></td>
                      <td><span className={`status status-${row.status.toLowerCase()}`}>{row.status}</span></td>
                      <td className="num">{row.commits_analysed ?? '–'}</td>
                      <td>{utcDate(row.last_completed_at)}</td>
                      <td>
                        {row.status === 'Running' || row.status === 'Pending'
                          ? <Link to={href('/progress', { repo: row.repository_id })}>Show progress<Icon name="arrow" size={16} /></Link>
                          : <Link to={href('/overview', { repo: row.repository_id })}>Open<Icon name="arrow" size={16} /></Link>}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ))}
        </Loaded>
      </section>
    </div>
  );
}

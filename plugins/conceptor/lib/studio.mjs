import { spawnSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { resolve } from 'node:path';
import { computeNegativeFirewallViolations } from './check.mjs';
import { computeMeaningDiff } from './diff.mjs';
import { extractSourceExcerpt, loadConceptorGraph } from './graph.mjs';
import { computeHorizon } from './horizon.mjs';
import { computeStrike } from './strike.mjs';
import { computeXray } from './xray.mjs';

function collectMeaningTimeline(rootDir, conceptorDirRel = '.conceptor') {
  try {
    const res = spawnSync(
      'git',
      [
        '--no-optional-locks',
        '-c',
        'core.fsmonitor=false',
        'log',
        '-n',
        '25',
        '--date=short',
        '--pretty=format:%h\t%ad\t%s',
      ],
      { cwd: rootDir, encoding: 'utf8', timeout: 3000, windowsHide: true, shell: false },
    );
    if (res.status !== 0 || !res.stdout) return [];
    return res.stdout
      .split(/\r?\n/)
      .filter(Boolean)
      .map((line) => {
        const [hash, date, ...rest] = line.split('\t');
        return { hash, date, subject: rest.join('\t') };
      });
  } catch {
    return [];
  }
}

export async function buildStudioPayload(rootDir, conceptorDir = '.conceptor') {
  const absRoot = resolve(rootDir);
  const graph = loadConceptorGraph(absRoot, conceptorDir);
  const horizon = computeHorizon(graph);
  const xray = await computeXray(graph);
  const firewallViolations = computeNegativeFirewallViolations(graph);
  const timeline = collectMeaningTimeline(absRoot, conceptorDir);

  const nodes = graph.records.map((rec) => {
    const sources = rec.sourceCitations
      .slice(0, 3)
      .map((c) => extractSourceExcerpt(graph, c, 280))
      .filter(Boolean);
    const matchedFiles = rec.kind === 'lens' ? graph.lensMatches.get(rec.id)?.files ?? [] : [];
    return {
      id: rec.id,
      kind: rec.kind,
      status: rec.status,
      title: rec.title,
      relPath: rec.relPath,
      conditions: rec.conditions,
      reopenWhen: rec.reopenWhen,
      matchedFiles,
      checks: rec.checks.map((c) => c.id),
      sources,
    };
  });

  const edges = [];
  for (const list of graph.outgoing.values()) {
    for (const e of list) {
      if (e.type === 'mentions') continue;
      edges.push({
        from: e.from,
        to: e.to,
        type: e.type,
        status: e.status,
        stopsAt: e.stopsAt,
      });
    }
  }

  return {
    rootDir: absRoot,
    generatedAt: new Date().toISOString(),
    nodes,
    edges,
    horizon,
    xray,
    firewallViolations,
    timeline,
  };
}

function escapeJsonForHtml(obj) {
  return JSON.stringify(obj).replace(/</g, '\\u003c').replace(/>/g, '\\u003e').replace(/&/g, '\\u0026');
}

export function renderStudioHtml(payload) {
  const embedded = escapeJsonForHtml(payload);
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Conceptor Orbital Studio</title>
<style>
  :root {
    --bg: #0b0f17; --panel: #121826; --border: #243047; --text: #e6edf7; --muted: #8b9bb8;
    --gold: #f5b942; --cyan: #38bdf8; --violet: #a78bfa; --red: #f87171; --green: #34d399;
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--text); font: 14px/1.45 "Segoe UI", system-ui, sans-serif; display: grid; grid-template-rows: auto 1fr auto; height: 100vh; overflow: hidden; }
  header { display: flex; gap: 12px; align-items: center; padding: 12px 16px; background: var(--panel); border-bottom: 1px solid var(--border); }
  header h1 { margin: 0; font-size: 16px; letter-spacing: .04em; color: var(--gold); white-space: nowrap; }
  .strike-form { display: flex; flex: 1; gap: 8px; }
  .strike-form input { flex: 1; background: #090d14; border: 1px solid var(--border); color: var(--text); padding: 8px 12px; border-radius: 6px; font-family: Consolas, monospace; }
  .strike-form button { background: var(--gold); color: #0b0f17; border: 0; padding: 8px 14px; border-radius: 6px; font-weight: 700; cursor: pointer; }
  .main { display: grid; grid-template-columns: 1fr 380px; min-height: 0; }
  .stage { position: relative; overflow: hidden; background: radial-gradient(circle at 40% 35%, #162033 0%, #0b0f17 70%); }
  svg { width: 100%; height: 100%; display: block; }
  aside { background: var(--panel); border-left: 1px solid var(--border); padding: 14px; overflow-y: auto; }
  .pill { display: inline-block; font: 11px/1 Consolas, monospace; padding: 3px 7px; border-radius: 999px; border: 1px solid var(--border); margin: 0 4px 4px 0; }
  .pill.sovereign { border-color: var(--gold); color: var(--gold); }
  .pill.derived { border-color: var(--cyan); color: var(--cyan); }
  .pill.barnacle { border-color: var(--red); color: var(--red); }
  .card { background: #0d1320; border: 1px solid var(--border); border-radius: 8px; padding: 10px 12px; margin-bottom: 10px; }
  .card h3 { margin: 0 0 6px; font-size: 13px; color: var(--cyan); }
  pre { margin: 6px 0 0; white-space: pre-wrap; font: 12px/1.4 Consolas, monospace; color: #cbd5e1; }
  footer { display: flex; align-items: center; gap: 12px; padding: 8px 16px; background: var(--panel); border-top: 1px solid var(--border); font-size: 12px; color: var(--muted); }
  footer input[type=range] { flex: 1; }
</style>
</head>
<body>
<header>
  <h1>CONCEPTOR ORBITAL STUDIO</h1>
  <form class="strike-form" id="strikeForm">
    <input id="strikeInput" placeholder='Preview a pivot with a concept ID or alias, e.g. "Scrap public-website"' />
    <button type="submit">Strike Preview</button>
  </form>
</header>
<div class="main">
  <div class="stage"><svg id="graphSvg" viewBox="0 0 960 620"></svg></div>
  <aside id="inspector"></aside>
</div>
<footer>
  <span>Timeline</span>
  <input id="timeSlider" type="range" min="0" max="0" value="0" />
  <span id="timeLabel">Current HEAD</span>
</footer>
<script>
const STATE = ${embedded};
const svg = document.getElementById('graphSvg');
const inspector = document.getElementById('inspector');
const strikeForm = document.getElementById('strikeForm');
const strikeInput = document.getElementById('strikeInput');
const slider = document.getElementById('timeSlider');
const timeLabel = document.getElementById('timeLabel');
let activeStrike = null;
let activeDiff = null;
let selectedId = STATE.nodes[0]?.id || null;

function esc(value) {
  return String(value ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

const layout = new Map();
STATE.nodes.forEach((n, idx) => {
  const angle = (idx / Math.max(1, STATE.nodes.length)) * Math.PI * 2;
  const radius = n.kind === 'concept' ? 175 : n.kind === 'lens' ? 275 : 230;
  layout.set(n.id, { x: 480 + Math.cos(angle) * radius, y: 310 + Math.sin(angle) * radius });
});

function nodeColor(n) {
  if (activeStrike) {
    if (activeStrike.retiredConceptIds?.includes(n.id)) return '#f87171';
    if (activeStrike.reopened?.some(r => r.conceptId === n.id) || activeStrike.tripwires?.some(t => t.conceptId === n.id)) return '#fbbf24';
    if (activeStrike.transplants?.some(t => t.conceptId === n.id)) return '#38bdf8';
  }
  if (n.status === 'candidate') return '#a78bfa';
  if (n.kind === 'lens') return '#38bdf8';
  if (n.kind === 'pattern') return '#34d399';
  return '#f5b942';
}

function renderGraph() {
  svg.innerHTML = '';
  for (const e of STATE.edges) {
    const a = layout.get(e.from); const b = layout.get(e.to);
    if (!a || !b) continue;
    const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
    line.setAttribute('x1', a.x); line.setAttribute('y1', a.y);
    line.setAttribute('x2', b.x); line.setAttribute('y2', b.y);
    line.setAttribute('stroke', (e.type === 'forbids' || e.type === 'blind_to') ? '#f87171' : '#334155');
    line.setAttribute('stroke-width', (e.type === 'forbids' || e.type === 'blind_to') ? '2.5' : '1.4');
    if (e.type === 'forbids' || e.type === 'blind_to') line.setAttribute('stroke-dasharray', '6 4');
    svg.appendChild(line);
  }
  for (const n of STATE.nodes) {
    const pos = layout.get(n.id);
    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
    g.style.cursor = 'pointer';
    g.addEventListener('click', () => { selectedId = n.id; renderInspector(); renderGraph(); });
    const c = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
    c.setAttribute('cx', pos.x); c.setAttribute('cy', pos.y);
    c.setAttribute('r', n.id === selectedId ? 24 : 18);
    c.setAttribute('fill', '#0d1320');
    c.setAttribute('stroke', nodeColor(n));
    c.setAttribute('stroke-width', n.id === selectedId ? '3.5' : '2');
    const t = document.createElementNS('http://www.w3.org/2000/svg', 'text');
    t.setAttribute('x', pos.x); t.setAttribute('y', pos.y + 34);
    t.setAttribute('text-anchor', 'middle'); t.setAttribute('fill', '#e6edf7');
    t.setAttribute('font-size', '11'); t.setAttribute('font-family', 'Consolas, monospace');
    t.textContent = n.id;
    g.appendChild(c); g.appendChild(t); svg.appendChild(g);
  }
}

function renderInspector() {
  const s = STATE.xray.summary;
  const n = STATE.nodes.find(x => x.id === selectedId);
  let html = '<div class="card"><h3>Bloodline X-Ray</h3>'
    + '<span class="pill sovereign">Sovereign: ' + esc(s.sovereignFiles) + ' (' + esc(s.sovereignLoc) + ' LOC)</span>'
    + '<span class="pill derived">Derived: ' + esc(s.derivedFiles) + ' (' + esc(s.derivedLoc) + ' LOC)</span>'
    + '<span class="pill barnacle">Barnacles: ' + esc(s.barnacleFiles) + ' (' + esc(s.barnacleLoc) + ' LOC)</span>'
    + '</div>';
  if (activeStrike) {
    html += '<div class="card"><h3>Orbital Strike Preview</h3><pre>'
      + 'Review intent: ' + esc(activeStrike.intentIssues?.join('; ') || 'none') + '\\n'
      + 'Retire: ' + esc(activeStrike.retiredConceptIds?.join(', ') || 'none') + '\\n'
      + 'Inspect: ' + esc(activeStrike.inspectFiles?.join(', ') || 'none') + '\\n'
      + 'Inspect checks: ' + esc(activeStrike.inspectChecks?.join(', ') || 'none') + '\\n'
      + 'Vaporize code: ' + esc(activeStrike.vaporize?.codeFiles?.join(', ') || 'none') + '\\n'
      + 'Orphan tests: ' + esc(activeStrike.vaporize?.testFiles?.join(', ') || 'none') + '\\n'
      + 'Transfer candidates: ' + esc(activeStrike.transplants?.map(t => t.conditions + ' -> ' + t.target).join('; ') || 'none') + '\\n'
      + 'Reopened: ' + esc(activeStrike.reopened?.map(r => r.conceptId + ' -- ' + r.reason).join('; ') || 'none') + '\\n'
      + 'Tripwires: ' + esc(activeStrike.tripwires?.map(t => t.ref).join(', ') || 'none') + '\\n'
      + 'Other premises: ' + esc(activeStrike.premisesToReview?.join(', ') || 'none')
      + '</pre></div>';
  }
  if (activeDiff) {
    const ev = (activeDiff.evolved || []).map(x => '~ ' + x.summary);
    const ad = (activeDiff.added || []).map(x => '+ ' + x.summary);
    const rt = (activeDiff.retired || []).map(x => '- ' + x.summary);
    const br = (activeDiff.broken || []).map(x => '! ' + x.summary);
    const review = (activeDiff.reworded || []).map(x => '? ' + x.summary);
    const rows = [...ad, ...ev, ...rt, ...review, ...br];
    html += '<div class="card"><h3>Timeline Meaning Diff (' + esc(activeDiff.baseRef) + '..' + esc(activeDiff.headRef) + ')</h3><pre>'
      + esc((activeDiff.stats?.filesChanged ?? 0) + ' files changed | verdict: ' + (activeDiff.verdict || 'unchanged'))
      + (rows.length ? '\\n' + esc(rows.join('\\n')) : '\\nNo structural findings')
      + '</pre></div>';
  }
  if (n) {
    html += '<div class="card"><h3>[[' + esc(n.id) + ']] (' + esc(n.kind) + ', ' + esc(n.status) + ')</h3>'
      + '<div>' + esc(n.title || '') + '</div>'
      + (n.matchedFiles.length ? '<pre>Files: ' + esc(n.matchedFiles.slice(0, 8).join(', ')) + '</pre>' : '')
      + (n.sources.length ? '<pre>Source: ' + esc(n.sources[0].excerpt) + '</pre>' : '')
      + '</div>';
  }
  if (STATE.xray.barnacles.length > 0) {
    html += '<div class="card"><h3>Barnacle Hit List</h3><pre>'
      + esc(STATE.xray.barnacles.slice(0, 10).map(b => '[' + b.kind + '] ' + b.file).join('\\n'))
      + '</pre></div>';
  }
  inspector.innerHTML = html;
}

strikeForm.addEventListener('submit', async (ev) => {
  ev.preventDefault();
  const q = strikeInput.value.trim();
  if (!q) { activeStrike = null; renderGraph(); renderInspector(); return; }
  try {
    const res = await fetch('/api/strike?q=' + encodeURIComponent(q));
    if (res.ok) activeStrike = await res.json();
  } catch {
    activeStrike = { retiredConceptIds: [], vaporize: { codeFiles: [], testFiles: [] }, transplants: [], reopened: [], tripwires: [] };
  }
  renderGraph(); renderInspector();
});

if (STATE.timeline.length > 0) {
  slider.max = String(STATE.timeline.length - 1);
  slider.value = '0';
  const updateTime = () => {
    const item = STATE.timeline[Number(slider.value)];
    if (item) timeLabel.textContent = item.hash + ' (' + item.date + ') ' + item.subject;
  };
  slider.addEventListener('input', updateTime);
  slider.addEventListener('change', async () => {
    const item = STATE.timeline[Number(slider.value)];
    if (!item) return;
    try {
      const res = await fetch('/api/diff?range=' + encodeURIComponent(item.hash + '..HEAD'));
      if (res.ok) {
        activeDiff = await res.json();
        renderInspector();
      }
    } catch {
      // Static HTML export runs offline without live /api/diff endpoint.
    }
  });
  updateTime();
}

renderGraph();
renderInspector();
</script>
</body>
</html>`;
}

export async function exportStudioHtml(rootDir, outputPath, conceptorDir = '.conceptor') {
  const payload = await buildStudioPayload(rootDir, conceptorDir);
  const html = renderStudioHtml(payload);
  writeFileSync(resolve(outputPath), html, 'utf8');
  return { outputPath: resolve(outputPath), nodeCount: payload.nodes.length, edgeCount: payload.edges.length };
}

export async function startStudioServer(options = {}) {
  const rootDir = resolve(options.rootDir ?? process.cwd());
  const conceptorDir = options.conceptorDir ?? '.conceptor';
  const port = Number(options.port ?? 4242);

  const server = createServer(async (req, res) => {
    try {
      const url = new URL(req.url ?? '/', 'http://127.0.0.1');
      if (url.pathname === '/') {
        const payload = await buildStudioPayload(rootDir, conceptorDir);
        res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
        res.end(renderStudioHtml(payload));
        return;
      }
      if (url.pathname === '/api/state') {
        const payload = await buildStudioPayload(rootDir, conceptorDir);
        res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' });
        res.end(JSON.stringify(payload));
        return;
      }
      if (url.pathname === '/api/strike') {
        const q = url.searchParams.get('q') ?? '';
        const graph = loadConceptorGraph(rootDir, conceptorDir);
        const strike = computeStrike(graph, { prompt: q });
        res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' });
        res.end(JSON.stringify(strike));
        return;
      }
      if (url.pathname === '/api/diff') {
        const range = url.searchParams.get('range') ?? 'HEAD';
        const diff = computeMeaningDiff(rootDir, { range, conceptorDir });
        res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' });
        res.end(JSON.stringify(diff));
        return;
      }
      res.writeHead(404, { 'Content-Type': 'application/json; charset=utf-8' });
      res.end(JSON.stringify({ error: 'Not found' }));
    } catch (error) {
      res.writeHead(500, { 'Content-Type': 'application/json; charset=utf-8' });
      res.end(JSON.stringify({ error: error.message }));
    }
  });

  await new Promise((resolveListen, rejectListen) => {
    server.once('error', rejectListen);
    server.listen(port, '127.0.0.1', () => resolveListen());
  });

  const addr = server.address();
  const actualPort = typeof addr === 'object' && addr ? addr.port : port;
  return {
    server,
    port: actualPort,
    url: `http://127.0.0.1:${actualPort}`,
    close: () => new Promise((r) => server.close(() => r())),
  };
}

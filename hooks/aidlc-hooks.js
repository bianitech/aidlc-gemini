#!/usr/bin/env node
// AIDLC plugin hooks adapted for Antigravity.
// Usage: node hooks/aidlc-hooks.js <session-start|pre-tool-use|stop>
// Reads JSON input from stdin, prints JSON output to stdout. Any error -> output {} and exit 0 so the session is never blocked.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const DOC_EXT = new Set(['.md', '.mdx', '.txt']);
const EDIT_TOOLS = new Set(['write_file', 'edit_file']);

const norm = (p) => String(p || '').replace(/\\+/g, '/');
const out = (obj) => process.stdout.write(JSON.stringify(obj));

function unquote(v) {
  if (typeof v !== 'string') return '';
  const trimmed = v.trim();
  if (trimmed.startsWith('"') && trimmed.endsWith('"')) {
    try {
      const parsed = JSON.parse(trimmed);
      if (typeof parsed === 'string') return parsed;
    } catch (_) { /* keep raw */ }
  }
  return v;
}

function getCwd(input) {
  return input.cwd || (Array.isArray(input.workspacePaths) && input.workspacePaths[0]) || '';
}

function getSessionId(input) {
  return String(input.conversationId || input.session_id || '');
}

function getTranscriptPath(input) {
  return String(input.transcriptPath || input.transcript_path || '');
}

// Absolute path of the documents directory (`docs_dir` in .aidlc/config.yml, default `docs`).
function docsDir(cwd) {
  let rel = 'docs';
  try {
    const m = fs.readFileSync(path.join(cwd, '.aidlc', 'config.yml'), 'utf8').match(/^docs_dir:\s*["']?([^\s"'#]+)/m);
    if (m) rel = m[1];
  } catch (_) { /* no config -> default */ }
  return norm(path.resolve(cwd, rel)).replace(/\/$/, '');
}

// Code file = not a document and not inside {docs_dir} (mockups, Excel test cases...) or .aidlc/ (config, retro logs).
function isCode(file, cwd) {
  const f = norm(file).toLowerCase();
  if (DOC_EXT.has(path.extname(f))) return false;
  return !cwd || ![docsDir(cwd), norm(path.resolve(cwd, '.aidlc'))].some((d) => f.startsWith(d.toLowerCase() + '/'));
}

// AIDLC documents of the open repo: { abs, readme, services } or null. Recognized by `id: DOCS`, because many repos have their own docs/README.md.
function projectDocs(cwd) {
  if (!cwd) return null;
  const abs = docsDir(cwd);
  const readmePath = `${abs}/README.md`;
  if (!fs.existsSync(readmePath)) return null;
  const readme = fs.readFileSync(readmePath, 'utf8');
  if (!/^id:\s*DOCS\b/m.test(readme)) return null;
  const dir = `${abs}/services`;
  const services = fs.existsSync(dir) ? fs.readdirSync(dir).filter((s) => fs.existsSync(`${dir}/${s}/README.md`)) : [];
  return { abs, readme, services };
}

const RETRO_LOG_GUIDE = norm(path.join(__dirname, '..', 'skills', 'retro', 'references', 'log.md'));

// Inject {docs_dir}/README.md of the project once per session start.
// Static AIDLC rules are already always-on via rules/AGENTS.md.
function sessionStart(input) {
  const info = projectDocs(getCwd(input));
  if (!info) return out({});
  const text = `This repo has AIDLC documents at \`${info.abs}\`.\n\n--- ${info.abs}/README.md ---\n${info.readme.slice(0, 8000)}\n`;
  out({ injectSteps: [{ systemMessage: { systemMessage: text } }] });
}

function readTranscript(transcriptPath) {
  const entries = [];
  if (!transcriptPath || !fs.existsSync(transcriptPath)) return entries;
  for (const l of fs.readFileSync(transcriptPath, 'utf8').split('\n')) {
    if (!l) continue;
    try { entries.push(JSON.parse(l)); } catch (_) { /* skip broken lines */ }
  }
  return entries;
}

function toolCallsOf(entry) {
  if (Array.isArray(entry.tool_calls)) return entry.tool_calls;
  return [];
}

function normalizeArgsText(args) {
  if (!args || typeof args !== 'object') return '';
  const parts = [];
  for (const v of Object.values(args)) {
    if (typeof v === 'string') parts.push(norm(unquote(v)));
    else if (v != null) parts.push(norm(JSON.stringify(v)));
  }
  return parts.join(' ').toLowerCase();
}

function extractFilePath(args) {
  if (!args || typeof args !== 'object') return '';
  return unquote(args.Path || args.path || args.file_path || args.TargetFile || '');
}

// The session has a non-edit tool call touching {docs_dir}/services: read_file, run_command... (absolute or relative path).
function servicesRead(entries, cwd, info) {
  const rel = norm(path.relative(cwd, info.abs)).toLowerCase();
  const inside = `/${path.basename(path.resolve(cwd)).toLowerCase()}/${rel}/services`; // also covers the /d/... form of Git Bash
  const relative = new RegExp(`(?<![\\w./-])(?:\\./)?${rel.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}/services(?![\\w-])`);
  return entries.some((e) => toolCallsOf(e).some((tc) => {
    if (EDIT_TOOLS.has(tc.name)) return false;
    const text = normalizeArgsText(tc.args);
    return text.includes(`${info.abs.toLowerCase()}/services`) || text.includes(inside) || relative.test(text);
  }));
}

// Last guard: editing a code file in the repo while the session has not read the service documents -> block once per session.
function preToolUse(input) {
  const cwd = getCwd(input);
  const info = projectDocs(cwd);
  const tc = input.toolCall || {};
  const raw = extractFilePath(tc.args);
  const sid = getSessionId(input);
  const transcriptPath = getTranscriptPath(input);
  if (!info || !info.services.length || !raw || !sid) return;
  if (!fs.existsSync(transcriptPath)) return; // no transcript -> cannot tell whether they were read, do not block by mistake
  const file = norm(path.resolve(cwd, raw)).toLowerCase();
  const rootPrefix = norm(path.resolve(cwd)).toLowerCase().replace(/\/$/, '') + '/';
  if (!isCode(file, cwd) || !file.startsWith(rootPrefix)) return;
  const marker = path.join(os.tmpdir(), `aidlc-docs-gate-${sid.replace(/[^\w-]/g, '')}`);
  if (fs.existsSync(marker) || servicesRead(readTranscript(transcriptPath), cwd, info)) return;
  fs.writeFileSync(marker, '');
  out({
    decision: 'deny',
    reason:
      `AIDLC: this session has not read the conventions of the service. Read ${info.abs}/services/{service}/README.md of the service that contains the file being edited ` +
      `and the files that its "When to read" table requires for this work, re-check the approach, and only then edit. Services with documents: ${info.services.join(', ')}. ` +
      'If the service being edited is not in the list, or the user has explicitly said that reading the documents is not needed, run the edit again: the hook blocks only once per session.',
  });
}

// Files written/edited: before and since the user's latest message.
function editedFiles(entries) {
  const isUserPrompt = (e) => e.type === 'USER_INPUT' && e.source === 'USER_EXPLICIT';
  let start = 0;
  for (let i = entries.length - 1; i >= 0; i--) {
    if (isUserPrompt(entries[i])) { start = i + 1; break; }
  }
  const collect = (list) => {
    const files = new Set();
    for (const e of list) {
      for (const tc of toolCallsOf(e)) {
        if (!EDIT_TOOLS.has(tc.name)) continue;
        const f = norm(extractFilePath(tc.args));
        if (f) files.add(f);
      }
    }
    return files;
  };
  return { before: collect(entries.slice(0, start)), thisTurn: [...collect(entries.slice(start))] };
}

// The session used an output-producing aidlc skill (every skill except retro).
const AIDLC_SKILL_PATH = /\/plugins\/aidlc\/skills\/(foundation|spec|develop|testcase|review|decision)\//i;
const AIDLC_SKILL_CMD = /\b\/?aidlc:(foundation|spec|develop|testcase|review|decision)\b/i;
function usedAidlcSkill(entries) {
  return entries.some((e) => {
    if (toolCallsOf(e).some((tc) => tc.name === 'read_file' && AIDLC_SKILL_PATH.test(norm(extractFilePath(tc.args))))) {
      return true;
    }
    return e.type === 'USER_INPUT' && typeof e.content === 'string' && AIDLC_SKILL_CMD.test(e.content);
  });
}

function stop(input) {
  const transcriptPath = getTranscriptPath(input);
  if (input.continuationActive || input.terminationReason === 'USER_CANCELED' || !transcriptPath) {
    return out({});
  }
  const entries = readTranscript(transcriptPath);
  const { before, thisTurn: files } = editedFiles(entries);
  if (!files.length) return out({});
  const sid = getSessionId(input).replace(/[^\w-]/g, '');
  const code = files.filter((f) => isCode(f, getCwd(input)));
  const tasks = [];
  // Suggest review once per session: marker keyed by conversationId.
  const reviewMarker = sid && path.join(os.tmpdir(), `aidlc-review-${sid}`);
  if (code.length && !(reviewMarker && fs.existsSync(reviewMarker))) {
    if (reviewMarker) fs.writeFileSync(reviewMarker, '');
    const list = code.slice(0, 10).join(', ') + (code.length > 10 ? ` (+${code.length - 10} file)` : '');
    tasks.push(
      `Review: this turn edited code: ${list}. ` +
      'If the change is significant (not just text/copy, a single config, rename, format, log/comment, typo, or a small isolated function): add one line suggesting a review with the aidlc review skill ' +
      '(recommend opening a new session to avoid bias), and if the feature has no test cases for this part yet, suggest the aidlc testcase skill. If already suggested in this session, skip it.'
    );
  }
  const info = code.length && projectDocs(getCwd(input));
  if (info && info.services.length && !servicesRead(entries, getCwd(input), info)) {
    tasks.push(
      `Docs: this turn edited code but the session does not appear to have read ${info.abs}/services/ (services with documents: ${info.services.join(', ')}). ` +
      'If the service just edited is not in the list, a subagent has read them instead, or the user has explicitly said that reading is not needed, skip this. Otherwise: ' +
      `read ${RETRO_LOG_GUIDE} and write a \`docs-rule\` retro log (session ${String(getSessionId(input) || 'unknown').slice(0, 8)}), without asking the user; ` +
      'then read the documents of the service, re-check the changes just made and tell the user if anything goes against the conventions.'
    );
  }
  // Retro only when this turn re-edits a file edited in an earlier turn — a sign the user asked to redo the output.
  if (files.some((f) => before.has(f)) && usedAidlcSkill(entries)) {
    tasks.push(
      'Retro: this turn re-edited a file edited earlier; if the user\'s latest message corrects, criticizes or asks to redo output (documents/code) produced by an aidlc skill ' +
      `-> read ${RETRO_LOG_GUIDE} and write a retro log (session ${String(getSessionId(input) || 'unknown').slice(0, 8)}), without asking the user.`
    );
  }
  if (!tasks.length) return out({});
  out({
    decision: 'continue',
    reason: `AIDLC: ${tasks.map((t, i) => `(${i + 1}) ${t}`).join(' ')} Skip any item that does not apply; if none applies -> end immediately, say nothing more.`,
  });
}

const handlers = {
  'session-start': sessionStart,
  'pre-tool-use': preToolUse,
  stop,
};

let raw = '';
process.stdin.on('data', (d) => { raw += d; });
process.stdin.on('end', () => {
  try {
    const handler = handlers[process.argv[2]];
    if (handler) handler(raw.trim() ? JSON.parse(raw) : {});
    // unknown subcommand: no output
  } catch (_) {
    // fail open
  }
  process.exit(0);
});

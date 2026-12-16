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

// Absolute path of a directory key in aidlc.config.yml (no config/key -> default).
function configDir(cwd, key, def) {
  let rel = def;
  try {
    const m = fs.readFileSync(path.join(cwd, 'aidlc.config.yml'), 'utf8').match(new RegExp(`^${key}:\\s*["']?([^\\s"'#]+)`, 'm'));
    if (m) rel = m[1];
  } catch (_) { /* no config -> default */ }
  return norm(path.resolve(cwd, rel)).replace(/\/$/, '');
}

// Code file = not a document and not inside {retro_dir} (retro logs .yml written by the retro skill are not code).
function isCode(file, cwd) {
  const f = norm(file).toLowerCase();
  if (DOC_EXT.has(path.extname(f))) return false;
  return !cwd || !f.startsWith(configDir(cwd, 'retro_dir', 'docs/retro').toLowerCase() + '/');
}

// Steering of the open repo: { abs, files }, or null if the repo has no steering directory.
function steeringInfo(cwd) {
  if (!cwd) return null;
  const abs = configDir(cwd, 'steering_dir', 'docs/steerings');
  if (!fs.existsSync(abs)) return null;
  const files = [];
  for (const d of fs.readdirSync(abs, { withFileTypes: true })) {
    if (d.isFile() && d.name.endsWith('.md')) files.push(`${abs}/${d.name}`);
    else if (d.isDirectory()) {
      for (const f of fs.readdirSync(path.join(abs, d.name))) {
        if (f.endsWith('.md')) files.push(`${abs}/${d.name}/${f}`);
      }
    }
  }
  return { abs, files };
}

const STEERING_RULE =
  'Before analyzing, designing, choosing a solution or editing code for the project, you MUST read steering, even for small changes, ' +
  'following a mockup or Vibe code. Do not judge a request as "small" to skip it.';

const STEERING_READ =
  'The entry point is `{project}/product.md` (determine the project from overview.md); read the other steering files of the project per ' +
  'Section 0 (Steering Map) of product.md — when writing or changing code, always read both `tech.md` and `structure.md`.';

const RETRO_LOG_GUIDE = norm(path.join(__dirname, '..', 'skills', 'retro', 'references', 'log.md'));

// Inject dynamic workspace steering (overview.md + file list) once per session start.
// Static AIDLC rules are already always-on via rules/AGENTS.md.
function sessionStart(input) {
  const info = steeringInfo(getCwd(input));
  if (!info) return out({});
  const overviewPath = `${info.abs}/overview.md`;
  const overview = fs.existsSync(overviewPath) ? fs.readFileSync(overviewPath, 'utf8').slice(0, 8000) : '';
  const others = info.files.filter((f) => f !== overviewPath);
  const text =
    `This repo has steering at \`${info.abs}\`.\n` +
    `AIDLC steering: ${STEERING_RULE} If the request is unrelated to the project's code/docs, ignore this.\n` +
    `${STEERING_READ} Existing steering files: ${others.join(', ') || '(none yet)'}\n` +
    (overview ? `\n--- ${overviewPath} ---\n${overview}\n` : '');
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

// The session has a non-edit tool call touching the steering directory (read_file, run_command, etc.).
function steeringRead(entries, info) {
  const dir = info.abs.toLowerCase();
  return entries.some((e) => toolCallsOf(e).some((tc) =>
    !EDIT_TOOLS.has(tc.name) && normalizeArgsText(tc.args).includes(dir)));
}

// Last guard: editing a code file in the repo while the session has not read steering -> block once per session.
function preToolUse(input) {
  const cwd = getCwd(input);
  const info = steeringInfo(cwd);
  const tc = input.toolCall || {};
  const raw = extractFilePath(tc.args);
  const sid = getSessionId(input);
  const transcriptPath = getTranscriptPath(input);
  if (!info || !raw || !sid || !transcriptPath) return;
  const file = norm(path.resolve(cwd, raw)).toLowerCase();
  const rootPrefix = norm(path.resolve(cwd)).toLowerCase().replace(/\/$/, '') + '/';
  if (!isCode(file, cwd) || !file.startsWith(rootPrefix)) return;
  const marker = path.join(os.tmpdir(), `aidlc-steering-gate-${sid.replace(/[^\w-]/g, '')}`);
  if (fs.existsSync(marker) || steeringRead(readTranscript(transcriptPath), info)) return;
  fs.writeFileSync(marker, '');
  out({
    decision: 'deny',
    reason:
      `AIDLC: steering has not been read. ${STEERING_RULE} Read ${info.abs}/overview.md. ${STEERING_READ} ` +
      `Existing steering files: ${info.files.join(', ')}. Re-check the solution against steering, then edit the code.`,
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

// The session used an output-producing aidlc skill (develop/spec/testcase/review).
const AIDLC_SKILL_PATH = /\/plugins\/aidlc\/skills\/(develop|spec|testcase|review)\//i;
const AIDLC_SKILL_CMD = /\b\/?aidlc:(develop|spec|testcase|review)\b/i;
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
      '(recommend opening a new session to avoid bias), and if the spec has no test cases for this part, suggest the aidlc testcase skill.'
    );
  }
  const info = code.length && steeringInfo(getCwd(input));
  if (info && !steeringRead(entries, info)) {
    tasks.push(
      `Steering: this turn edited code but the whole session has not read steering (${info.abs}). ` +
      `Read ${RETRO_LOG_GUIDE} and write a steering-violation retro log (session ${String(getSessionId(input) || 'unknown').slice(0, 8)}), without asking the user; ` +
      'then read the project\'s steering, re-check the changes just made and tell the user if anything contradicts steering.'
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

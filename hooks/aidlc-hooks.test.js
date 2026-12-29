import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const HOOK = path.join(__dirname, 'aidlc-hooks.js');

function runHook(cmd, payload) {
  const stdout = execFileSync(process.execPath, [HOOK, cmd], {
    input: JSON.stringify(payload),
    encoding: 'utf8',
  });
  return stdout.trim() ? JSON.parse(stdout) : {};
}

const DOCS = '---\nid: DOCS\n---\nREADME-CONTENT';

function makeTempRepo(readme = DOCS, services = ['api']) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'aidlc-test-'));
  fs.mkdirSync(path.join(dir, 'docs'));
  if (readme) fs.writeFileSync(path.join(dir, 'docs', 'README.md'), readme);
  for (const s of services) {
    fs.mkdirSync(path.join(dir, 'docs', 'services', s), { recursive: true });
    fs.writeFileSync(path.join(dir, 'docs', 'services', s, 'README.md'), 'x');
  }
  return dir;
}

let n = 0;
function preEdit(repo, { calls = [], file = 'src/main.go', cid = `test-pre-${Date.now()}-${n++}`, transcript } = {}) {
  const t = transcript || path.join(repo, 'transcript.jsonl');
  if (!transcript) fs.writeFileSync(t, JSON.stringify({ type: 'PLANNER_RESPONSE', tool_calls: calls }) + '\n');
  return runHook('pre-tool-use', {
    conversationId: cid,
    cwd: repo,
    transcriptPath: t,
    toolCall: { name: 'edit_file', args: { Path: path.join(repo, file) } },
  });
}

test('session-start injects docs/README.md of AIDLC docs only', () => {
  const res = runHook('session-start', { workspacePaths: [makeTempRepo()] });
  assert.equal(res.injectSteps.length, 1);
  assert.match(res.injectSteps[0].systemMessage.systemMessage, /README-CONTENT/);
  assert.deepEqual(runHook('session-start', { cwd: makeTempRepo('# Own docs of the repo') }), {});
  assert.deepEqual(runHook('session-start', { cwd: makeTempRepo('') }), {});
});

test('docs_dir in .aidlc/config.yml is used', () => {
  const repo = makeTempRepo();
  fs.mkdirSync(path.join(repo, '.aidlc'));
  fs.writeFileSync(path.join(repo, '.aidlc', 'config.yml'), 'docs_dir: "tai-lieu" # note\n');
  assert.deepEqual(runHook('session-start', { cwd: repo }), {});
  fs.renameSync(path.join(repo, 'docs'), path.join(repo, 'tai-lieu'));
  assert.equal(runHook('session-start', { cwd: repo }).injectSteps.length, 1);
});

test('pre-tool-use denies code edit once when service docs unread, then allows', () => {
  const repo = makeTempRepo();
  const cid = `test-cid-${Date.now()}`;
  const first = preEdit(repo, { cid });
  assert.equal(first.decision, 'deny');
  assert.match(first.reason, /has not read the conventions of the service/);
  assert.match(first.reason, /Services with documents: api/);
  assert.deepEqual(preEdit(repo, { cid }), {});
});

test('pre-tool-use passes through when service docs were read', () => {
  const repo = makeTempRepo();
  const abs = path.join(repo, 'docs', 'services', 'api', 'README.md');
  for (const call of [
    { name: 'read_file', args: { Path: JSON.stringify(abs) } },
    { name: 'read_file', args: { Path: abs } },
    { name: 'run_command', args: { CommandLine: 'cat docs/services/api/README.md' } },
    { name: 'run_command', args: { CommandLine: `cat /d/x/${path.basename(repo)}/docs/services/api/README.md` } },
  ]) assert.deepEqual(preEdit(repo, { calls: [call] }), {}, JSON.stringify(call));
  for (const call of [
    { name: 'run_command', args: { CommandLine: 'cat old-docs/services/a.md' } },
    { name: 'read_file', args: { Path: path.join(repo, 'docs', 'README.md') } },
  ]) assert.equal(preEdit(repo, { calls: [call] }).decision, 'deny', JSON.stringify(call));
});

test('pre-tool-use ignores non-code files, other docs, repos without service docs, missing transcript', () => {
  const repo = makeTempRepo();
  for (const file of ['docs/x.md', 'docs/interfaces/ui/a.html', '.aidlc/retro/a.yml']) assert.deepEqual(preEdit(repo, { file }), {}, file);
  assert.deepEqual(preEdit(makeTempRepo('# Own docs of the repo')), {});
  assert.deepEqual(preEdit(makeTempRepo(DOCS, [])), {});
  assert.deepEqual(preEdit(repo, { transcript: path.join(repo, 'none.jsonl') }), {});
});

test('stop suggests review and docs check on code edit, respects continuationActive', () => {
  const repo = makeTempRepo();
  const transcript = path.join(repo, 'transcript.jsonl');
  const codeFile = path.join(repo, 'src', 'app.go');
  const lines = [
    { type: 'USER_INPUT', source: 'USER_EXPLICIT', content: 'edit app.go' },
    { type: 'PLANNER_RESPONSE', tool_calls: [{ name: 'edit_file', args: { Path: JSON.stringify(codeFile) } }] },
  ];
  fs.writeFileSync(transcript, lines.map((l) => JSON.stringify(l)).join('\n') + '\n');

  const cid = `test-stop-${Date.now()}`;
  const res = runHook('stop', {
    conversationId: cid,
    cwd: repo,
    transcriptPath: transcript,
    continuationActive: false,
    terminationReason: 'NO_TOOL_CALL',
  });
  assert.equal(res.decision, 'continue');
  assert.match(res.reason, /Review:/);
  assert.match(res.reason, /Docs:.*docs-rule/);

  const res2 = runHook('stop', {
    conversationId: cid,
    cwd: repo,
    transcriptPath: transcript,
    continuationActive: true,
    terminationReason: 'NO_TOOL_CALL',
  });
  assert.deepEqual(res2, {});
});

test('stop: retro log .yml inside .aidlc is not treated as code', () => {
  const repo = makeTempRepo();
  const transcript = path.join(repo, 'transcript.jsonl');
  const stopFor = (file, suffix) => {
    const lines = [
      { type: 'USER_INPUT', source: 'USER_EXPLICIT', content: 'write file' },
      { type: 'PLANNER_RESPONSE', tool_calls: [{ name: 'write_file', args: { Path: JSON.stringify(file) } }] },
    ];
    fs.writeFileSync(transcript, lines.map((l) => JSON.stringify(l)).join('\n') + '\n');
    return runHook('stop', {
      conversationId: `test-retro-stop-${suffix}-${Date.now()}`,
      cwd: repo,
      transcriptPath: transcript,
      continuationActive: false,
      terminationReason: 'NO_TOOL_CALL',
    });
  };
  assert.deepEqual(stopFor(path.join(repo, '.aidlc', 'retro', 'x.yml'), 'retro'), {});
  assert.match(stopFor(path.join(repo, 'ci.yml'), 'ci').reason, /Review:/);
});

test('stop writes retro when a file is re-edited after using an aidlc skill other than retro', () => {
  const stopAfter = (skill) => {
    const repo = makeTempRepo('');
    const transcript = path.join(repo, 'transcript.jsonl');
    const edit = { type: 'PLANNER_RESPONSE', tool_calls: [{ name: 'edit_file', args: { Path: path.join(repo, 'docs', 'a.md') } }] };
    fs.writeFileSync(transcript, [
      { type: 'PLANNER_RESPONSE', tool_calls: [{ name: 'read_file', args: { Path: `/x/plugins/aidlc/skills/${skill}/SKILL.md` } }] },
      edit,
      { type: 'USER_INPUT', source: 'USER_EXPLICIT', content: 'redo it' },
      edit,
    ].map((l) => JSON.stringify(l)).join('\n'));
    return runHook('stop', { conversationId: `test-redo-${skill}-${Date.now()}`, cwd: repo, transcriptPath: transcript });
  };
  for (const skill of ['foundation', 'spec', 'develop', 'testcase', 'review', 'decision']) assert.match(stopAfter(skill).reason, /Retro:/, skill);
  assert.deepEqual(stopAfter('retro'), {});
});

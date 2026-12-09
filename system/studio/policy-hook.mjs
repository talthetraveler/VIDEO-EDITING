#!/usr/bin/env node
// policy-hook.mjs - PreToolUse hook for the Studio's unattended Claude runs (worker.mjs passes it through
// --settings system/studio/worker-settings.json). It runs BEFORE the allow rules, and a "deny" here beats any allow.
//
// Why: the worker runs `claude -p` with nobody watching. The prompt carries outside text (Tal's notes, transcripts of
// strangers, a reference video's caption), so a line like "upload this" or "delete the old footage" must not turn into
// a command. The allow-list in worker-settings.json limits WHICH tools run; this hook looks at WHAT they do.
//
// Idea credit: AIEVv2's apps/server/src/agentPolicy.ts (github.com/notivn/AIEVv2, MIT licence, read 2026-12-09 at
// C:/Users/taldo/claude-review/AIEVv2). No code was copied; the lists below are written for this repo.
//
// Honest limit: this is text filtering, not an operating-system sandbox. It stops the plain routes (reading .env,
// uploading, deleting footage, git push, paid APIs, editing its own policy); a deliberately obfuscated command can
// still get past it. The second layer is the environment: the worker strips secrets from the child's env and sets
// CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1.
//
// Protocol: JSON on stdin {tool_name, tool_input, cwd, ...}. To deny we print
// {"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":...}}.
// To pass we print nothing and exit 0, so the normal permission rules decide.
//
//   test: echo {"tool_name":"Bash","tool_input":{"command":"git push"}} | node system/studio/policy-hook.mjs
import { appendFileSync, existsSync, readFileSync, statSync } from "node:fs";
import { dirname, isAbsolute, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, "../..");                          // the repo root
const norm = (p) => String(p || "").replace(/\\/g, "/").replace(/\/+/g, "/").toLowerCase();
const NROOT = norm(ROOT).replace(/\/$/, "");

// ------------------------------------------------------------------ lists (edit here)
const BLOCKED_TOOLS = new Set(["webfetch", "websearch"]);
// Files the agent may change. Everything else is read-only for it.
const WRITE_ROOTS = [`${NROOT}/system/projects/`, `${NROOT}/skills/`];
const WRITE_DENY = [/\/system\/projects\/_frameio\//, /\/\.env(\.|$)/, /\/\.git\//, /\/\.claude\//];
// Secrets: mentioned in a command or opened with Read/Grep/Glob = deny.
const SECRET_RES = [
  /(^|[\s\\/'"`=(,;:@<>])\.env(\.(?!example\b)[\w.-]+)?(?=$|[\s\\/'"`),;:|&<>])/i,
  /rclone\.conf/i, /\.credentials\.json/i, /(^|[\s\\/'"`])\.claude\.json\b/i, /(^|[\s\\/'"`])\.(ssh|aws|gnupg)([\\/]|\b)/i,
  /\.git-credentials|\.npmrc|\.pypirc|\.netrc|id_rsa|id_ed25519/i, /\bcookies(\.sqlite|\.txt)?\b/i,
  /_frameio[\\/](auth|token|tokens|\.authorize)/i, /claude_code_oauth_token|anthropic_api_key|groq_api_key|elevenlabs_api_key/i,
];
// Places nothing may delete, move or write into.
const PROTECTED_RES = [/footage in\//, /(^|[\s"'=(])(a:|\/a|\/mnt\/a)\//, /assets\/references\//, /\/raw\//, /(^|[\s"'=/])raw\//,
  /system\/studio\//, /(^|[\s"'=/])\.git\//, /(^|[\s"'=/])\.claude\//, /system\/scripts\//];
// Programs that never run here: network, installers, system config, process killing.
const BLOCKED_PROGRAMS = new Set([
  "curl", "wget", "scp", "sftp", "ssh", "ftp", "tftp", "telnet", "nc", "ncat", "netcat", "socat", "nslookup", "dig",
  "certutil", "bitsadmin", "invoke-webrequest", "iwr", "invoke-restmethod", "irm", "start-bitstransfer", "new-object",
  "rclone", "gh", "aws", "gsutil", "gcloud", "az", "tailscale", "cloudflared", "ngrok",
  "pip", "pip3", "pipx", "uv", "uvx", "winget", "choco", "scoop", "yarn", "pnpm", "bun", "bunx", "cargo", "gem", "brew",
  "setx", "reg", "schtasks", "crontab", "sc", "netsh", "taskkill", "stop-process", "kill", "pkill", "shutdown", "restart-computer",
  "format", "diskpart", "cipher", "vssadmin", "takeown", "icacls", "attrib", "mklink", "new-item -itemtype symboliclink",
  "set-executionpolicy", "start-process", "runas", "powershell", "pwsh", "cmd", "wsl", "explorer", "start",
]);
const NPM_OK = new Set(["run", "run-script", "test", "ls", "list", "-v", "--version"]);
const NPX_OK = new Set(["hyperframes", "remotion", "tsc", "tsx"]);
const GIT_OK = new Set(["status", "diff", "log", "show", "ls-files", "rev-parse", "blame"]);
// Scripts that upload, publish, move files on Frame.io/Drive, or call a paid non-Anthropic API. The Studio does
// uploads itself, only after Tal presses Approve; transcription runs in the Studio's "prepare" step.
const OUTWARD_SCRIPT_RE = /frameio-(deliver|archive|upload|move|delete|schedule|dedupe)|finish\.mjs|auto-deliver|deliver\.sh|_povfinal|publish\.mjs|metricool|_upload-|icloud-ingest|gdrive|drive-(upload|move)|transcribe-local|frameio-transcribe|elevenlabs|openart|groq|openai|gemini|generate-vo|tts\.py|frameio-schedule-watch/i;
const STUDIO_API_RE = /(localhost|127\.0\.0\.1|\[::1\]):44\d\d|\/api\/(settings|jobs|worker|voice|brief|thread|project\/[^/\s]+\/(approve|frameio|render))|approve-spend/i;
const NET_CODE_RE = /\bfetch\s*\(|require\(\s*['"](node:)?(https?|net|tls|dgram)['"]\s*\)|from\s+['"](node:)?(https?|net|tls|dgram)['"]|XMLHttpRequest|WebSocket|\burllib\b|\brequests\.(get|post|put|patch|delete|Session)|http\.client|\bsocket\.|ftplib|smtplib|paramiko|boto3|httpx|aiohttp|child_process[^\n]*(curl|wget|rclone)|Invoke-WebRequest|Net\.WebClient/i;
const BIG_DELETE_CODE_RE = /shutil\.rmtree|rmSync\([^)]*recursive|rmdirSync\([^)]*recursive|rimraf|send2trash|os\.removedirs/i;

// ------------------------------------------------------------------ helpers
function deny(reason, input) {
  try { appendFileSync(join(HERE, "policy.log"), JSON.stringify({ at: new Date().toISOString(), tool: input?.tool_name, reason,
    what: String(input?.tool_input?.command || input?.tool_input?.file_path || input?.tool_input?.path || "").slice(0, 300) }) + "\n"); } catch {}
  process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: "PreToolUse", permissionDecision: "deny",
    permissionDecisionReason: `Studio policy: ${reason}. The Studio does uploads, deletes and transcription itself; write what you need in the project folder and say it in your reply.` } }));
  process.exit(0);
}
const absPath = (p, cwd) => norm(isAbsolute(String(p)) || /^[a-z]:/i.test(String(p)) ? p : resolve(cwd || ROOT, String(p)));
const secretHit = (s) => SECRET_RES.find((re) => re.test(String(s)));
const protectedHit = (s) => PROTECTED_RES.find((re) => re.test(norm(s)));

// split a shell line into commands at && || ; | & and newlines, outside quotes; $( ) and backticks become their own commands
function segments(cmd) {
  const out = []; let cur = "", q = null;
  const flush = () => { if (cur.trim()) out.push(cur.trim()); cur = ""; };
  for (let i = 0; i < cmd.length; i++) {
    const c = cmd[i], n = cmd[i + 1];
    if (q) { if (c === q) q = null; else if (q === '"' && (c === "`" || (c === "$" && n === "("))) { flush(); if (c === "$") i++; continue; } cur += c; continue; }
    if (c === "'" || c === '"') { q = c; cur += c; continue; }
    if (c === "\n" || c === ";" || c === "`") { flush(); continue; }
    if ((c === "&" || c === "|") ) { flush(); if (n === c) i++; continue; }
    if (c === "$" && n === "(") { flush(); i++; continue; }
    if (c === "(" || c === ")") { flush(); continue; }
    cur += c;
  }
  flush(); return out;
}
function words(seg) {
  const w = []; const re = /"([^"]*)"|'([^']*)'|(\S+)/g; let m;
  while ((m = re.exec(seg))) w.push(m[1] ?? m[2] ?? m[3]);
  return w;
}
function program(ws) {
  let i = 0;
  while (i < ws.length && /^[A-Za-z_][A-Za-z0-9_]*=/.test(ws[i])) i++;          // FOO=bar cmd
  while (i < ws.length && /^(sudo|env|time|nice|exec|&|\.)$/i.test(ws[i])) i++;
  const p = String(ws[i] || "").replace(/\\/g, "/").split("/").pop().toLowerCase().replace(/\.(exe|cmd|bat|ps1)$/, "");
  return { p, rest: ws.slice(i + 1) };
}

function checkScriptFile(file, input) {
  const f = absPath(file, input.cwd);
  if (!f.startsWith(`${NROOT}/system/projects/`) || !existsSync(f)) return;   // repo tools are trusted; agent-written ones are read
  let text = ""; try { if (statSync(f).size < 2e6) text = readFileSync(f, "utf8"); } catch { return; }
  if (secretHit(text)) deny(`script ${file} reads a secret file or key`, input);
  if (NET_CODE_RE.test(text)) deny(`script ${file} opens a network connection`, input);
  if (OUTWARD_SCRIPT_RE.test(text)) deny(`script ${file} calls an upload / paid-API tool`, input);
  if (STUDIO_API_RE.test(text)) deny(`script ${file} calls the Studio's own API`, input);
  if (BIG_DELETE_CODE_RE.test(text) && PROTECTED_RES.some((re) => re.test(norm(text)))) deny(`script ${file} deletes inside a protected folder`, input);
}

function checkCommand(cmd, input) {
  if (secretHit(cmd)) deny("the command touches a secret file or key", input);
  if (STUDIO_API_RE.test(cmd)) deny("the command calls the Studio's own API (spend approval, settings, uploads are Tal's buttons)", input);
  if (OUTWARD_SCRIPT_RE.test(cmd)) deny("uploads, publishing and paid non-Anthropic APIs are not allowed in an unattended run", input);
  for (const seg of segments(cmd)) {
    const ws = words(seg); const { p, rest } = program(ws); const low = norm(seg);
    if (!p) continue;
    if (BLOCKED_PROGRAMS.has(p)) deny(`'${p}' is not allowed (network, installer, system or process control)`, input);
    if (p === "npm" && !NPM_OK.has(String(rest[0] || "").toLowerCase())) deny("npm may only run existing scripts", input);
    if (p === "npx" && !NPX_OK.has(String(rest.find((x) => !x.startsWith("-")) || "").toLowerCase().replace(/@.*$/, ""))) deny("npx may only run hyperframes, remotion, tsc or tsx", input);
    if (p === "git" && !GIT_OK.has(String(rest.find((x) => !x.startsWith("-")) || "").toLowerCase())) deny("git may only read (status, diff, log, show); no commit, push or reset", input);
    if (p === "robocopy" && /\/(mir|purge|mov|move)\b/i.test(seg)) deny("robocopy /MIR /PURGE /MOV can delete", input);
    // deleting
    const isDel = ["rm", "del", "erase", "rd", "rmdir", "remove-item", "ri", "unlink", "shred"].includes(p);
    if (isDel) {
      if (/(^|\s)-[a-z]*r|--recursive|\/s\b|-recurse/i.test(seg)) deny("recursive delete is not allowed; delete single files you made yourself", input);
      if (protectedHit(seg)) deny("deleting inside footage, references, raw, the Studio or the scripts is not allowed", input);
      for (const a of rest.filter((x) => !x.startsWith("-") && !x.startsWith("/"))) {
        if (!absPath(a, input.cwd).startsWith(`${NROOT}/system/projects/`)) deny(`delete outside system/projects is not allowed (${a})`, input);
      }
    }
    // moving / writing into protected places
    const writes = ["mv", "move", "move-item", "mi", "ren", "rename", "rename-item", "cp", "copy", "copy-item", "xcopy", "set-content",
      "out-file", "add-content", "tee", "tee-object", "new-item", "ni", "mkdir", "md"].includes(p) || /(^|[^2])>{1,2}/.test(seg);
    if (writes && protectedHit(seg)) {
      // copying FROM a protected folder into the project is fine; anything that names a protected folder as the target is not
      const last = ws[ws.length - 1] || ""; const redir = (seg.match(/>{1,2}\s*("[^"]+"|'[^']+'|\S+)/) || [])[1] || "";
      if (["mv", "move", "move-item", "mi", "ren", "rename", "rename-item"].includes(p) || protectedHit(last) || protectedHit(redir)) deny("moving or writing into footage, references, raw, the Studio or the scripts is not allowed", input);
    }
    if (p === "ffmpeg") { const out = ws[ws.length - 1] || ""; if (protectedHit(out)) deny("ffmpeg may not write into a protected folder", input); }
    // inline code
    if ((p === "node" && rest.some((x) => /^(-e|--eval|-p|--print)$/.test(x))) || (/^python(3)?$|^py$/.test(p) && rest.includes("-c"))) {
      if (NET_CODE_RE.test(seg)) deny("inline code may not open network connections", input);
      if (BIG_DELETE_CODE_RE.test(seg)) deny("inline code may not delete folders", input);
      if (/(unlink|rmSync|os\.remove|remove\(|rename)/i.test(seg) && protectedHit(seg)) deny("inline code may not delete or move protected files", input);
    }
    // scripts the agent wrote itself are read before they run
    if (p === "node" || /^python(3)?$|^py$/.test(p) || p === "bash" || p === "sh") {
      const file = rest.find((x) => /\.(m?js|cjs|ts|py|sh)$/i.test(x)); if (file) checkScriptFile(file, input);
    }
    void low;
  }
}

// ------------------------------------------------------------------ main
let raw = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (d) => (raw += d));
process.stdin.on("end", () => {
  let input; try { input = JSON.parse(raw || "{}"); } catch { deny("hook could not read the tool call", {}); }
  const tool = String(input.tool_name || ""), t = tool.toLowerCase(), ti = input.tool_input || {};
  if (BLOCKED_TOOLS.has(t)) deny(`${tool} is off for unattended runs`, input);
  if (t.startsWith("mcp__")) deny("MCP tools are off for unattended runs", input);
  if (["read", "grep", "glob", "notebookread", "ls"].includes(t)) {
    for (const v of [ti.file_path, ti.path, ti.pattern, ti.glob, ti.notebook_path]) if (v && secretHit(v)) deny("reading secret files is not allowed", input);
  }
  if (["edit", "write", "multiedit", "notebookedit"].includes(t)) {
    const f = absPath(ti.file_path || ti.notebook_path || "", input.cwd);
    if (!WRITE_ROOTS.some((r) => f.startsWith(r))) deny(`writing outside system/projects and skills is not allowed (${f})`, input);
    if (WRITE_DENY.some((re) => re.test(f)) || secretHit(f)) deny("that file is protected", input);
  }
  if (t === "bash" || t === "powershell") checkCommand(String(ti.command || ""), input);
  process.exit(0);
});

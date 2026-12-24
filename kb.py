#!/usr/bin/env python3
"""Tiny project memory. Needs only Python 3. Run: python3 kb.py help"""
import datetime, hashlib, json, os, re, shutil, sys, time
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAX_CORE = 4000                      # AGENTS.md is loaded every session, so keep it small
NAG_EVERY = 10                       # replies without a save before the Stop hook asks once
DEAD = ("rejected", "superseded", "closed", "dropped", "done")
PROTOCOL = r"## Protocol\n.*?(?=\n## |\Z)"
SECRET = re.compile(r"\bsk-[\w-]{20,}|AKIA[0-9A-Z]{16}|\bgh[pousr]_\w{30,}|AIza[\w-]{30,}|PRIVATE KEY-----")

CORE = """# {name} - project memory

## Protocol
- This file is loaded memory. Open nothing else until the task needs it.
- Look up before asking or guessing: `python3 kb.py find <words>` | `get <ID>` | `ls [D|F|Q|E|X]`. Never read ledger.tsv, notes/, docs/, archive/ or kb.py whole.
- Save the moment it happens: `add D "text" -s proposed` | `set D-001 accepted` | `note E-001 "detail"`.
- Prefixes: D decision, F feature, Q question, E evidence, X dead end (what failed and why), L milestone (`-s log`).
- Skip chatter and what project files already show. Never save secrets.
- Give numbers, units, paths and who verified; unchecked = "unverified".
- Only the owner makes a record `accepted`. Never delete: `set <ID> superseded`.
- After a finished task: `now next "..."` (also goal, phase, task, blocker).
- Handoff: `brief` (small) or `pack` (exact).
- No shell: append `ID<TAB>status<TAB>date<TAB>text` to memory/ledger.tsv; last line per ID wins.

## Now
- goal:
- phase:
- task:
- blocker:
- next:

## Rules

## Facts
"""

def today():
    return datetime.date.today().isoformat()

def die(msg):
    sys.exit("error: " + msg)

def clean(text):
    if SECRET.search(text):
        die("looks like a secret key, not saved")
    return " ".join(text.split())    # one record = one line, no tabs

def ledger():
    return ROOT / "memory" / "ledger.tsv"

def rows():
    if not ledger().exists():
        die("no memory here, run: python3 kb.py init")
    lines = ledger().read_text(encoding="utf-8").splitlines()
    return [l.split("\t", 3) for l in lines if l.count("\t") >= 3]

def latest():
    return {r[0]: r for r in rows()}  # later lines overwrite earlier ones

def append(row):
    old = ledger().read_text(encoding="utf-8")
    gap = "\n" if old and not old.endswith("\n") else ""
    with ledger().open("a", encoding="utf-8", newline="\n") as f:
        f.write(gap + "\t".join(row) + "\n")

def is_live(status):
    s = status.lower()
    return not s.startswith(DEAD) and "(see " not in s

def show(r):
    return "%s [%s] %s" % (r[0], r[1], r[3])

@contextmanager
def lock():                          # stops two agents taking the same ID
    path = ROOT / "memory" / ".lock"
    for _ in range(100):
        try:
            os.close(os.open(path, os.O_CREAT | os.O_EXCL))
            break
        except (FileExistsError, PermissionError):
            time.sleep(0.1)
    else:
        die("memory is locked; delete memory/.lock if no other agent is running")
    try:
        yield
    finally:
        path.unlink()

def install_hooks(folder):
    py = "python" if os.name == "nt" else "python3"
    targets = ((".claude/settings.json", '"$CLAUDE_PROJECT_DIR"/kb.py'), (".codex/hooks.json", "kb.py"))
    for name, script in targets:
        path = folder / name
        try:
            cfg = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        except ValueError:
            print("skipped %s: it is not valid JSON" % name)
            continue
        for event in ("SessionStart", "PreCompact", "Stop"):
            groups = cfg.setdefault("hooks", {}).setdefault(event, [])
            if "kb.py" not in json.dumps(groups):   # keep other hooks, add ours once
                groups.append({"hooks": [{"type": "command", "command": "%s %s hook" % (py, script)}]})
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")

def init(args):                      # also upgrades an older copy
    here = Path.cwd()
    (here / "memory" / "notes").mkdir(parents=True, exist_ok=True)
    (here / "memory" / "ledger.tsv").touch()
    (here / "memory" / ".gitignore").write_text(".state.json\n.lock\n")
    block = CORE.format(name=args[0] if args else here.name)
    agents = here / "AGENTS.md"
    text = agents.read_text(encoding="utf-8") if agents.exists() else ""
    ours = [m for m in re.finditer(PROTOCOL, text, re.S) if "kb.py" in m.group(0)]
    if ours:                         # refresh only our protocol section
        new = re.search(PROTOCOL, block, re.S).group(0)
        text = text[:ours[0].start()] + new + text[ours[0].end():]
    else:                            # keep whatever was already there
        text = text + "\n" + block if text else block
    agents.write_text(text, encoding="utf-8")
    claude = here / "CLAUDE.md"
    old = claude.read_text(encoding="utf-8") if claude.exists() else ""
    if "@AGENTS.md" not in old:
        claude.write_text("@AGENTS.md\n" + old, encoding="utf-8")
    mine = here / "kb.py"
    if mine.resolve() != Path(__file__).resolve():
        if not mine.exists() or "Tiny project memory" in mine.read_text(encoding="utf-8"):
            shutil.copy(__file__, mine)
    install_hooks(here)
    print("ready. In Rules, write only what an agent cannot work out from the files.")

def add(args):
    status = "open"
    if "-s" in args:
        i = args.index("-s")
        status = args[i + 1]
        args = args[:i] + args[i + 2:]
    if len(args) != 2:
        die('use: add PREFIX "text" [-s status]')
    prefix, text = args
    text = clean(text)
    with lock():
        for r in latest().values():
            if r[0].startswith(prefix + "-") and r[3] == text and is_live(r[1]):
                return print(r[0] + " (already saved)")
        nums = [int(m.group(1)) for r in rows()
                if (m := re.fullmatch(re.escape(prefix) + r"-(\d+)", r[0]))]
        new_id = "%s-%03d" % (prefix, max(nums, default=0) + 1)
        append([new_id, clean(status), today(), text])
    print(new_id)

def set_(args):
    if len(args) not in (2, 3):
        die('use: set ID status ["new text"]')
    with lock():
        old = latest().get(args[0]) or die("unknown ID " + args[0])
        text = args[2] if len(args) == 3 else old[3]
        append([old[0], clean(args[1]), today(), clean(text)])

def note(args):
    if len(args) != 2 or args[0] not in latest():
        die('use: note ID "detail" (ID must exist)')
    clean(args[1])                  # refuses secrets
    path = ROOT / "memory" / "notes" / (args[0] + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as f:
        f.write("[%s] %s\n" % (today(), args[1]))

def now(args):
    if len(args) != 2:
        die('use: now KEY "value"')
    path = ROOT / "AGENTS.md"
    text = path.read_text(encoding="utf-8")
    line = "- %s: %s" % (args[0], clean(args[1]))
    head, sep, tail = text.partition("## Now\n")
    if not sep:
        die("AGENTS.md has no '## Now' section")
    body, sep2, rest = tail.partition("\n## ")
    body, found = re.subn(r"(?m)^- %s:.*$" % re.escape(args[0]), lambda m: line, body)
    if not found:
        body = body.rstrip("\n") + "\n" + line + "\n"
    path.write_text(head + sep + body + sep2 + rest, encoding="utf-8")

def ls(args):
    every = "--all" in args
    wanted = [a for a in args if a != "--all"]
    for r in latest().values():
        if wanted and not r[0].startswith(wanted[0] + "-"):
            continue
        if every or is_live(r[1]):
            print(show(r))

def get(args):
    if len(args) != 1:
        die("use: get ID")
    hist = [r for r in rows() if r[0] == args[0]] or die("unknown ID")
    for r in hist:
        print(r[2], show(r))
    path = ROOT / "memory" / "notes" / (args[0] + ".md")
    if path.exists():
        print("---\n" + path.read_text(encoding="utf-8").rstrip())

def memory_files(every=False):
    files = [ROOT / "AGENTS.md", ledger()]
    subs = ["notes", "docs"] + (["archive"] if every else [])
    for sub in subs:
        files += sorted(p for p in (ROOT / "memory" / sub).rglob("*") if p.is_file())
    return files

def find(args):                      # best matches first, current records only
    if not args:
        die("use: find word [word...]")
    words = {w.lower() for w in args}
    lines = [(show(r), show(r)) for r in latest().values()]
    for p in memory_files():
        if p == ledger():
            continue
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            lines.append((line, "%s:%d: %s" % (p.relative_to(ROOT).as_posix(), n, line)))
    hits = [(sum(w in text.lower() for w in words), out) for text, out in lines]
    hits = sorted((h for h in hits if h[0]), key=lambda h: -h[0])
    print("\n".join(out[:160] for _, out in hits[:8]) or "no match")

def brief(args):
    core = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    state = re.sub(PROTOCOL, "", core, flags=re.S)
    live = [r for r in latest().values() if is_live(r[1])]
    logs = [r for r in live if r[0].startswith(("L-", "S-"))]
    print("PROJECT BRIEF. You have no files: report changes as ID, status, text.")
    print("Only the owner approves. Do not invent what is missing; ask for `get <ID>`.\n")
    print(state.rstrip() + "\n\n## Records")
    for r in live:
        if r not in logs:
            print(show(r))
    for r in logs[-3:]:
        print(show(r))

def pack(args):
    out = sys.stdout.buffer
    out.write(b"KB-PACK 1. Exact project memory. Read AGENTS.md first; last ledger line per ID wins.\n"
              b"No file access? Report changes as `add` / `set` commands for the owner.\n")
    for p in memory_files("--all" in args):
        data = p.read_bytes()
        name = p.relative_to(ROOT).as_posix()
        sha = hashlib.sha256(data).hexdigest()[:12]
        out.write(("@@FILE %d %s %s\n" % (len(data), sha, name)).encode() + data + b"\n")
    out.write(b"@@END\n")

def unpack(args):
    if len(args) != 2:
        die("use: unpack PACKFILE NEWFOLDER")
    data = Path(args[0]).read_bytes()
    dest = Path(args[1]).resolve()
    if dest.exists() and any(dest.iterdir()):
        die("target folder is not empty")
    pos = data.find(b"@@FILE ")
    files = []
    while pos >= 0 and data.startswith(b"@@FILE ", pos):
        end = data.index(b"\n", pos)
        _, size, sha, name = data[pos:end].decode().split(" ", 3)
        body = data[end + 1 : end + 1 + int(size)]
        if hashlib.sha256(body).hexdigest()[:12] != sha:
            die("damaged in transfer: " + name)
        target = (dest / name).resolve()
        if dest not in target.parents:
            die("unsafe path: " + name)
        files.append((target, body))
        pos = end + 1 + int(size) + 1
    if not files or not data.startswith(b"@@END", pos):
        die("pack is incomplete")
    for target, body in files:          # write only after everything checked out
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body)
    shutil.copy(__file__, dest / "kb.py")
    (dest / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    (dest / "memory" / "notes").mkdir(parents=True, exist_ok=True)
    install_hooks(dest)
    (dest / "memory" / ".gitignore").write_text(".state.json\n.lock\n")
    print("restored %d files, all checksums match" % len(files))

def check(args):
    bad, warn = [], []
    ids = latest()
    for n, line in enumerate(ledger().read_text(encoding="utf-8").splitlines(), 1):
        if line and line.count("\t") != 3:
            bad.append("ledger line %d is malformed" % n)
    for p in (ROOT / "memory" / "notes").glob("*.md"):
        if p.stem not in ids:
            bad.append("note without a record: " + p.name)
    size = (ROOT / "AGENTS.md").stat().st_size
    if size > MAX_CORE:
        warn.append("AGENTS.md is %d bytes (limit %d): move detail into notes" % (size, MAX_CORE))
    for r in ids.values():
        if len(r[3]) > 250:
            warn.append(r[0] + " text is long: move detail into a note")
    print("\n".join(["BAD: " + b for b in bad] + ["warn: " + w for w in warn]) or
          "ok: %d records, core %d bytes" % (len(ids), size))
    if bad:
        sys.exit(1)

def hook(args):                      # called by Claude Code / Codex, not by the agent
    data = json.loads(sys.stdin.buffer.read() or b"{}")
    event = data.get("hook_event_name")
    if event == "SessionStart":
        if data.get("source") == "compact":
            print("Context was compacted. Save any decision, result or dead end that memory lacks.")
        recent = rows()[-5:]
        if recent:
            print("Latest memory changes:")
            for r in recent:
                print(r[2], show(r)[:160])
    elif event == "PreCompact":
        print("Keep exactly, with numbers and paths, every decision, result and dead end not yet saved with kb.py.")
    elif event == "Stop":
        path = ROOT / "memory" / ".state.json"
        try:
            state = json.loads(path.read_text())
        except (OSError, ValueError):
            state = {}
        sig = max(p.stat().st_mtime_ns for p in memory_files())
        if state.get("sig") != sig:          # something was saved, start counting again
            state = {"sig": sig, "turns": 0}
        state["turns"] += 1
        ask = state["turns"] >= NAG_EVERY and not data.get("stop_hook_active")
        if ask:
            state["turns"] = 0
        path.write_text(json.dumps(state))
        reason = "Memory check: save any unsaved decision, result or dead end with kb.py. If none, reply only: memory current."
        print(json.dumps({"decision": "block", "reason": reason} if ask else {}))

CMDS = {"init": init, "add": add, "set": set_, "note": note, "now": now, "ls": ls, "get": get,
        "find": find, "brief": brief, "pack": pack, "unpack": unpack, "check": check, "hook": hook}

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")   # Windows consoles default to another encoding
    if len(sys.argv) < 2 or sys.argv[1] not in CMDS:
        print("commands: " + " ".join(CMDS))
    else:
        CMDS[sys.argv[1]](sys.argv[2:])

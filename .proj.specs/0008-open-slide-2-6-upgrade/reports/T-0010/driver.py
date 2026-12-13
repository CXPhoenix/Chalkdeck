# T-0010 recorded driver, version 5: runs rows 10–34 of the test plan as amended in revision 2 of the
# table (ticket Comment "Test plan table, revision 2"). Rows 1–9 stand as recorded; rows 35–36 run
# afterwards on the final HEAD.
#
# Usage: python3 -I driver.py <repo> <tmp>
#   <repo>  the working checkout of tickets/T-0010/open-slide-2-6-upgrade, committed and clean
#   <tmp>   an empty directory outside the repository, for scratch copies and browser profiles
# Environment: AB = the agent-browser CLI; NODE22_BIN = the bin directory of Node 22.x with pnpm 11.
#
# Definitions are traceability.md's (revision 6): scratch copy and its groups, cwd guard, dev server,
# control run, HTTP and browser harnesses, console error, renders, walk a deck, switch gate, public build.
# The driver stops at the first check that differs from Expected, stops every server and browser
# session it started, and exits 1. Output is printed with local paths replaced by <repo>, <tmp>, ~.
import hashlib, json, os, re, signal, subprocess, sys, threading, time
from urllib.parse import urlsplit

REPO, TMP = os.path.realpath(sys.argv[1]), os.path.realpath(sys.argv[2])
AB, NODE22 = os.environ["AB"], os.environ["NODE22_BIN"]
HOME = os.path.expanduser("~")
B0 = "a43482af0b264121b645748d6fb948f7b171605a"
B = "fde3940bc6fd734a6a914df9e072c6788bb272c4"
NEXT_THEMES_PREFIX = "Encountered a script tag while rendering React component"
ERROR_ELEMENTS = "[data-osd-slide-error], [role=\"alert\"]"
TITLES = {"ctf-competition-practice": "資安競賽實務 — ISIP.hs 種子師資研習",
          "fhsh-isiphs-demo": "FHSH AiSP × ISIP.hs — 範例 deck",
          "getting-started": "Getting started with open-slide"}
PRIVATE = ("fhsh-isiphs-demo", "getting-started")
DECKS = ["ctf-competition-practice", "fhsh-isiphs-demo", "getting-started"]
MANAGED_SKILLS = ("apply-comments", "create-slide", "create-theme", "current-slide", "slide-authoring")
SERVERS, BROWSERS, COPIES = [], [], []


# ---------- output and control ----------

def clean(text):
    text = text.replace(TMP, "<tmp>").replace(REPO, "<repo>")
    return text.replace(HOME, "~")


def out(*parts):
    print(clean(" ".join(str(p) for p in parts)), flush=True)


class Stop(Exception):
    pass


def expect(row, ok, what):
    out(f"[row {row}] {'PASS' if ok else 'FAIL'}: {what}")
    if not ok:
        raise Stop(f"row {row}: {what}")


def node_env(**extra):
    """The caller's environment without either open-slide variable, with Node 22 first on PATH."""
    env = {k: v for k, v in os.environ.items() if k not in ("OPEN_SLIDE_MANAGED_CORE", "OSD_BASE")}
    env["PATH"] = NODE22 + os.pathsep + env["PATH"]
    env.update(extra)
    return env


def run(shell_cmd, env=None, check=True):
    """One shell invocation, printed exactly as run. stdout and stderr share one stream, in order."""
    r = subprocess.run(["sh", "-c", shell_cmd], env=env or node_env(), stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True)
    out(f"$ {shell_cmd}\n{r.stdout.rstrip(chr(10)) or '(no output)'}\n(exit {r.returncode})")
    if check and r.returncode:
        raise Stop(f"command failed: {shell_cmd}")
    return r


def add_copy(name):
    path = os.path.join(TMP, name)
    run(f'cd "{REPO}" && git worktree add --detach "{path}" HEAD')
    COPIES.append(path)
    return path


def remove_copy(path):
    run(f'cd "{REPO}" && git worktree remove --force "{path}"')
    COPIES.remove(path)


def in_copy(tmp, cmd, guarded=False):
    """The scratch-copy form: `cd <tmp> && [guard &&] cmd`, as one invocation."""
    guard = f'test "$(git rev-parse --show-toplevel)" = "{tmp}" && ' if guarded else ""
    return f'cd "{tmp}" && {guard}{cmd}'


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


# ---------- servers ----------

class Server:
    def __init__(self, shell_cmd, env, name):
        self.name, self.lines = name, []
        out(f"--- start {name}: $ {shell_cmd}   [caller env: OPEN_SLIDE_MANAGED_CORE="
            f"{env.get('OPEN_SLIDE_MANAGED_CORE', '<unset>')}, OSD_BASE={env.get('OSD_BASE', '<unset>')}]")
        self.p = subprocess.Popen(["sh", "-c", shell_cmd], env=env, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, text=True, start_new_session=True)
        SERVERS.append(self)
        threading.Thread(target=self._drain, daemon=True).start()
        self.port = None
        for _ in range(600):
            m = re.search(r"Local\s+http://localhost:(\d+)/", self.text())
            if m:
                self.port = int(m.group(1))
                break
            if self.p.poll() is not None:
                break
            time.sleep(0.1)
        time.sleep(0.5)
        out("startup output:\n" + self.text().rstrip())
        if not self.port:
            raise Stop(f"{name}: no port in its startup output")
        out(f"port read from startup output: {self.port}")

    def text(self):
        return re.sub(r"\x1b\[[0-9;]*m", "", "\n".join(self.lines))

    def _drain(self):
        for line in self.p.stdout:
            self.lines.append(line.rstrip("\n"))

    def stop(self):
        if self.p.poll() is None:
            os.killpg(self.p.pid, signal.SIGINT)
            try:
                self.p.wait(10)
            except subprocess.TimeoutExpired:
                os.killpg(self.p.pid, signal.SIGKILL)
                self.p.wait()
        if self in SERVERS:
            SERVERS.remove(self)
        refused = self.port is None or subprocess.run(
            ["curl", "-sS", "-o", "/dev/null", f"http://localhost:{self.port}/"], capture_output=True).returncode != 0
        out(f"--- stopped {self.name} (exit {self.p.returncode}); port {self.port} refuses connections: {refused}")


def http(port, path, method="GET", body=None):
    """HTTP harness: curl -sS -i from this machine, no Origin header. Prints the full response."""
    cmd = f"curl -sS -i" + (f" -X {method}" if method != "GET" else "")
    if body is not None:
        cmd += f" -H 'Content-Type: application/json' -d '{body}'"
    cmd += f" 'http://localhost:{port}{path}'"
    r = subprocess.run(["sh", "-c", cmd], capture_output=True, text=True)
    out(f"$ {cmd}  (exit {r.returncode})\n{r.stdout.rstrip(chr(10))}{chr(10) + r.stderr if r.stderr else ''}")
    if r.returncode:
        raise Stop(f"curl failed (a refused connection fails the check): {cmd}")
    head, _, payload = r.stdout.replace("\r\n", "\n").partition("\n\n")
    return int(head.split()[1]), payload


# ---------- browser ----------

class Browser:
    """One agent-browser session in a fresh, empty profile directory, for one origin."""

    def __init__(self, name, origin):
        self.name, self.origin = name, origin
        self.env = dict(os.environ, AGENT_BROWSER_SESSION=name)
        closed = subprocess.run([AB, "close"], env=self.env, capture_output=True, text=True)
        out(f"--- browser {name}: closed any earlier session of that name (exit {closed.returncode}: "
            f"{(closed.stdout + closed.stderr).strip()[:120]!r})")
        for _ in range(150):
            listed = subprocess.run([AB, "session", "list"], capture_output=True, text=True).stdout
            if not re.search(rf"(^|\s){re.escape(name)}(\s|$)", listed):
                break
            time.sleep(0.1)
        else:
            raise Stop(f"session {name} still listed 15 s after closing it")
        out(f"session {name} absent from 'agent-browser session list' before launch")
        self.profile = os.path.join(TMP, f"profile-{name}")
        os.makedirs(self.profile)
        out(f"profile <tmp>/profile-{name}: created, {len(os.listdir(self.profile))} entries before launch")
        BROWSERS.append(self)
        r = subprocess.run([AB, "--profile", self.profile, "open", origin + "/"], env=self.env,
                           capture_output=True, text=True)
        said = (r.stdout + r.stderr).strip()
        out(f"launch with the new profile: exit {r.returncode}: {said[:200]!r}")
        if r.returncode or "--profile ignored" in said:
            raise Stop(f"browser {name} did not start with the new profile")
        self.ab("set", "viewport", "1440", "900")
        self.ab("wait", "--load", "networkidle")
        out(f"profile entries after launch: {len(os.listdir(self.profile))} (the browser writes into this directory)")
        out(f"localStorage keys at first load of {origin}: {self.ev('JSON.stringify(Object.keys(localStorage))')}")
        self.ab("find", "role", "button", "click", "--name", "Change language")
        time.sleep(0.5)
        self.ab("find", "role", "menuitemradio", "click", "--name", "English")
        time.sleep(0.5)
        self.ab("find", "role", "button", "click", "--name", "Change language")
        time.sleep(0.5)
        checked = self.ev("JSON.stringify([...document.querySelectorAll('[role=menuitemradio]')]"
                          ".filter(e=>e.getAttribute('aria-checked')==='true').map(e=>e.textContent.trim()))")
        self.ab("press", "Escape")
        size = self.ev("window.innerWidth + 'x' + window.innerHeight")
        out(f"language menu checked item: {checked}; viewport {size}")
        if json.loads(checked) != ["English"] or size != "1440x900":
            raise Stop(f"browser harness precondition failed on {origin}")

    def ab(self, *args, check=True):
        r = subprocess.run([AB, *args], env=self.env, capture_output=True, text=True)
        if check and r.returncode:
            raise Stop(f"agent-browser {' '.join(args)} failed ({r.returncode}): {(r.stdout + r.stderr).strip()[:300]}")
        return r.stdout.strip()

    def ev(self, js):
        raw = self.ab("eval", js)
        try:
            return json.loads(raw)
        except ValueError:
            raise Stop(f"eval did not return JSON: {raw[:200]!r}")

    def data(self, *args):
        return json.loads(self.ab(*args, "--json"))["data"]

    def nav(self, path, settle=1.5):
        """A fresh navigation: clear the console, page errors and request log, then load the page."""
        for a in (("console", "--clear"), ("errors", "--clear"), ("network", "requests", "--clear")):
            self.ab(*a)
        self.ab("open", self.origin + path)
        self.ab("wait", "--load", "networkidle")
        time.sleep(settle)
        self.ev("(document.activeElement && document.activeElement.blur(), 1)")

    def error_elements(self):
        return self.ev(f"document.querySelectorAll('{ERROR_ELEMENTS}').length")

    def judge(self, row, label):
        """No error element and no console error since the last nav() (console error as in revision 6)."""
        errors = [m for m in self.data("console")["messages"] if m.get("type") == "error"]
        next_themes = [m for m in errors if m.get("text", "").startswith(NEXT_THEMES_PREFIX)]
        counted = [m for m in errors if not m.get("text", "").startswith(NEXT_THEMES_PREFIX)] + next_themes[1:]
        page_errors = self.data("errors")["errors"]
        failed, excluded = [], 0
        for q in self.data("network", "requests")["requests"]:
            status, url = q.get("status"), urlsplit(q["url"])
            if status is not None and status < 400:
                continue
            if status == 404 and url.path == "/__agent/sessions" and not url.query:
                excluded += 1
                continue
            failed.append((q["method"], q["url"], status))
        elems = self.error_elements()
        out(f"[{label}] url={self.ab('get', 'url')} error-elements={elems} console-errors={len(counted)} "
            f"(next-themes message seen {len(next_themes)}, excluded {min(len(next_themes), 1)}) "
            f"page-errors={len(page_errors)} failed-requests={len(failed)} excluded-/__agent/sessions-404={excluded}")
        for m in counted:
            out("  console error:", m.get("text", "")[:400])
        for e in page_errors:
            out("  page error:", json.dumps(e, ensure_ascii=False)[:400])
        for f in failed:
            out("  failed request:", f)
        expect(row, elems == 0 and not counted and not page_errors and not failed, f"{label}: no error element, no console error")

    def close(self):
        self.ab("close", check=False)
        if self in BROWSERS:
            BROWSERS.remove(self)
        out(f"--- browser {self.name} closed")


# Slide content of the editor/deck view: the <main> element, its size, text length and media count.
SLIDE = ("(()=>{const m=document.querySelector('main');if(!m)return {main:false};const r=m.getBoundingClientRect();"
         "return {main:true,w:Math.round(r.width),h:Math.round(r.height),"
         "chars:m.innerText.replace(/\\s+/g,'').length,media:m.querySelectorAll('img,svg,canvas,video').length}})()")
NOTES = ("(()=>{const b=[...document.querySelectorAll('button')].map(x=>x.innerText.trim())"
         ".find(s=>/^Notes\\s+page \\d+\\/\\d+$/.test(s));return b||null})()")
# Present/embed position: every counter in the player chrome, as [index, total] pairs.
COUNTERS = ("JSON.stringify([...document.querySelectorAll('[data-osd-chrome] span.tabular-nums')]"
            ".map(s=>s.textContent.replace(/\\s+/g,'')).filter(t=>/^\\d+\\/\\d+$/.test(t)).map(t=>t.split('/').map(Number)))")


def shows_slide(s):
    return bool(s.get("main")) and s["w"] > 0 and s["h"] > 0 and (s["chars"] > 0 or s["media"] > 0)


def notes_page(b):
    t = b.ev(NOTES)
    if not t:
        raise Stop("the editor's 'Notes page N/M' indicator was not found")
    m = re.search(r"(\d+)/(\d+)", t)
    return int(m.group(1)), int(m.group(2))


def position(b):
    pairs = [tuple(p) for p in json.loads(b.ev(COUNTERS))]
    if not pairs or len(set(pairs)) != 1:
        raise Stop(f"player counters missing or disagreeing: {pairs}")
    return pairs[0]


def walk(b, row, deck):
    """Walk a deck: editor view, page 1, right arrow until the last page; every page shows its slide."""
    b.nav(f"/s/{deck}")
    cur, total = notes_page(b)
    expect(row, cur == 1, f"{deck}: the walk starts on page 1")
    seen = []
    while True:
        s, e = b.ev(SLIDE), b.error_elements()
        out(f"  {deck} page {cur}/{total}: error-elements={e} main={s.get('w')}x{s.get('h')} "
            f"text-chars={s.get('chars')} media={s.get('media')}")
        expect(row, e == 0 and shows_slide(s), f"{deck} page {cur} shows its slide, no error element")
        seen.append(cur)
        if cur == total:
            break
        b.ab("press", "ArrowRight")
        time.sleep(0.5)
        nxt, total = notes_page(b)
        if nxt != cur + 1:
            raise Stop(f"{deck}: right arrow moved from page {cur} to {nxt}")
        cur = nxt
    expect(row, seen == list(range(1, total + 1)), f"{deck}: pages 1..{total} each displayed once")
    b.judge(row, f"walk {deck}")
    return total


# ---------- rows ----------

def rows_10_11():
    s = Server(f'cd "{REPO}" && pnpm dev', node_env(), "dev server, working checkout")
    status, body = http(s.port, "/__agent/status")
    j = json.loads(body)
    expect(10, status == 200 and j.get("enabled") is False and j.get("providers") == [],
           "M10 GET /__agent/status: 200, enabled false, providers []")
    s.stop()
    s = Server(f'cd "{REPO}" && pnpm dev', node_env(OSD_BASE="/x/"), "dev server, working checkout, OSD_BASE=/x/ in the caller")
    status, _ = http(s.port, "/")
    expect(11, status == 200, "M18 GET / answers 200 with OSD_BASE=/x/ set in the calling shell")
    s.stop()


def rows_12_18():
    sw = add_copy("t0010-switch-copy")
    r = run(in_copy(sw, "node -v && pnpm -v && pnpm install --frozen-lockfile"))
    expect(12, "v22." in r.stdout and "\n11." in r.stdout and "Ignored build scripts" not in r.stdout,
           "M4 Node 22.x, pnpm 11, frozen install exit 0, no 'Ignored build scripts'")
    r = run(in_copy(sw, "pnpm exec open-slide sync:skills --dry-run"))
    expect(13, all(f"= {n} (unchanged)" in r.stdout for n in MANAGED_SKILLS) and "0 added, 0 updated, 5 unchanged" in r.stdout,
           "M5 the five managed skills unchanged")
    s = Server(in_copy(sw, "pnpm dev"), node_env(), "dev server, switch copy")
    for method, path, body in (("GET", "/__agent/sessions", None), ("POST", "/__agent/install", '{"provider":"claude"}')):
        status, payload = http(s.port, path, method, body)
        expect(14, status == 404 and json.loads(payload) == {"error": "agent panel disabled"},
               f"M11 {method} {path}: 404, agent panel disabled")
    s.stop()
    control = in_copy(sw, "exec env -u OPEN_SLIDE_MANAGED_CORE pnpm exec open-slide dev", guarded=True)

    def control_run(row, which):
        c = Server(control, node_env(), f"control run {which}, switch copy")
        status, payload = http(c.port, "/__update-check")
        latest = json.loads(payload).get("latest")
        expect(row, status == 200 and isinstance(latest, str) and re.match(r"^\d+\.\d+\.\d+", latest),
               f"M15 control run {which} valid: latest is a version string ({latest!r})")
        c.stop()

    control_run(15, "1 (before M14)")
    s = Server(in_copy(sw, "pnpm dev"), node_env(), "dev server, switch copy")
    status, payload = http(s.port, "/__update-check")
    j = json.loads(payload)
    expect(16, status == 200 and j.get("latest") is None and j.get("outdated") is False, "M14 latest null, outdated false")
    status, _ = http(s.port, "/__update-package", "POST")
    expect(17, status == 409, "M16 POST /__update-package answers 409")
    r = run(in_copy(sw, "git status --porcelain"))
    expect(17, r.stdout == "", "M16 the switch copy is unchanged")
    s.stop()
    control_run(18, "2 (after M16)")
    remove_copy(sw)


def row_19():
    bc = add_copy("t0010-base-copy")
    run(in_copy(bc, "pnpm install --frozen-lockfile"))
    for base, want_x in (("/x/", True), (None, False)):
        cmd = ("OSD_BASE=/x/ " if base else "") + "pnpm build"
        run(in_copy(bc, cmd), env=node_env())
        html = open(os.path.join(bc, "dist/index.html"), encoding="utf-8").read()
        values = re.findall(r"""\b(?:src|href)\s*=\s*["']([^"']*)["']""", html)
        rooted = [v for v in values if v.startswith("/")]
        out(f"root-relative src/href in dist/index.html ({'OSD_BASE=/x/' if base else 'OSD_BASE unset'}): {rooted}")
        ok = bool(rooted) and (all(v.startswith("/x/") for v in rooted) if want_x else not any(v.startswith("/x/") for v in rooted))
        expect(19, ok, f"M19 attributes {'all start with /x/' if want_x else 'none start with /x/'}")
    remove_copy(bc)


def row_20():
    r = run(f'cd "{REPO}" && pnpm build', check=False)
    expect(20, r.returncode == 0, "M20 pnpm build in the working checkout exits 0")


def rows_21_26():
    s = Server(f'cd "{REPO}" && pnpm dev', node_env(), "dev server, working checkout (browser rows)")
    b = Browser("t0010-dev", f"http://localhost:{s.port}")
    # Row 21 (M36)
    b.nav("/")
    links = json.loads(b.ev("JSON.stringify([...new Set([...document.querySelectorAll('a[href]')]"
                             ".map(a=>a.getAttribute('href')).filter(h=>/^\\/s\\/[^/?#]+$/.test(h)))].sort())"))
    out("home page deck links:", links)
    expect(21, links == sorted(f"/s/{d}" for d in DECKS), "M36 the home page lists the three decks")
    b.judge(21, "home page")
    # Row 22 (M21)
    pages = {d: walk(b, 22, d) for d in DECKS}
    out("page counts:", pages)
    # Row 23 (M22)
    b.nav("/themes")
    card = b.ev("(()=>{const btn=document.querySelector('[aria-label=\"Open theme FHSH AiSP × ISIP.hs Universal\"]');"
                "if(!btn)return {listed:false};const li=btn.closest('li');const prev=li.querySelector('[style*=\"--osd-bg\"]');"
                "const sw=[...li.querySelectorAll('span[style*=background]')].filter(x=>!(prev&&prev.contains(x)));"
                "return {listed:true,swatches:sw.length,colors:sw.map(x=>x.style.background)}})()")
    out("gallery card:", card)
    expect(23, card.get("listed") and card.get("swatches", 0) >= 1, "M22 the gallery lists the theme with at least one palette swatch")
    b.judge(23, "themes gallery")
    b.nav("/themes/fhsh-isiphs-universal")
    VIEW = ("(()=>{const pv=document.querySelector('[aria-label=\"Theme preview\"]');const m=document.body.innerText.match(/\\b(\\d{2})\\/(\\d{2})\\b/);"
            "const r=pv?pv.getBoundingClientRect():{width:0,height:0};return {pos:m?[+m[1],+m[2]]:null,w:Math.round(r.width),"
            f"h:Math.round(r.height),chars:pv?pv.innerText.replace(/\\s+/g,'').length:0,err:document.querySelectorAll('{ERROR_ELEMENTS}').length}}}})()")
    v = b.ev(VIEW)
    expect(23, v["pos"] and v["pos"][0] == 1, "the theme viewer starts on page 01")
    seen = []
    while True:
        out("  theme viewer:", v)
        expect(23, v["err"] == 0 and v["w"] > 0 and v["chars"] > 0, f"viewer page {v['pos']} shows its demo page, no error element")
        seen.append(v["pos"][0])
        if v["pos"][0] == v["pos"][1]:
            break
        b.ab("press", "ArrowRight")
        time.sleep(0.8)
        v = b.ev(VIEW)
    expect(23, seen == list(range(1, v["pos"][1] + 1)), f"viewer pages 1..{v['pos'][1]} each displayed once")
    b.judge(23, "theme viewer")
    # Row 24 (M23)
    b.nav("/s/ctf-competition-practice")
    STATE = ("JSON.stringify({fs:!!document.fullscreenElement,p:new URLSearchParams(location.search).get('p'),"
             "revealed:document.querySelectorAll('[data-osd-step=\"revealed\"]').length,"
             "pending:document.querySelectorAll('[data-osd-step=\"pending\"]').length})")

    def state():
        st = json.loads(b.ev(STATE))
        st["pos"] = position(b) if st["fs"] else None
        return st

    def stable():
        a = state()
        for _ in range(30):
            time.sleep(0.3)
            c = state()
            if c == a:
                return c
            a = c
        raise Stop("row 24: the present-mode state did not settle within 9 s")

    b.ab("find", "role", "button", "click", "--name", "Present", "--exact")
    time.sleep(2)
    prev = stable()
    out("  entered:", prev)
    expect(24, prev["fs"] and prev["pos"][0] == 1, "present mode entered (fullscreen) on page 1")
    total = prev["pos"][1]
    presses, unchanged, per_page = 0, 0, {}
    entry = {1: prev}
    while unchanged < 3:
        if presses >= 2000:
            raise Stop("row 24: more than 2000 presses")
        b.ab("press", "ArrowRight")
        presses += 1
        cur = stable()
        if cur == prev:
            unchanged += 1
            continue
        unchanged = 0
        if cur["pos"] == prev["pos"]:
            reveal = cur["revealed"] > prev["revealed"] and cur["pending"] < prev["pending"]
            out(f"  press {presses}: {'reveal' if reveal else 'OTHER'} -> {cur}")
            expect(24, reveal, f"press {presses} on page {cur['pos'][0]} revealed steps (revealed up, pending down)")
            per_page[cur["pos"][0]] = per_page.get(cur["pos"][0], 0) + 1
        else:
            out(f"  press {presses}: page -> {cur}")
            expect(24, cur["pos"][0] == prev["pos"][0] + 1 and prev["pending"] == 0,
                   f"page {prev['pos'][0]} -> {cur['pos'][0]}: one page forward, leaving page {prev['pos'][0]} with pending 0")
            entry[cur["pos"][0]] = cur
        prev = cur
    stepped = {p: s["pending"] for p, s in entry.items() if s["pending"] > 0}
    out(f"  presses={presses}; pages entered with pending steps: {stepped}; reveals per page: {per_page}; final={prev}")
    expect(24, len(stepped) > 0, "some pages had pending steps (positive control for the step checks)")
    expect(24, all(per_page.get(p, 0) >= 1 for p in stepped), "every stepped page was revealed by at least one press before leaving")
    expect(24, prev["pos"] == (total, total) and prev["p"] == str(total) and prev["pending"] == 0,
           f"last page {total}/{total} reached (URL p={prev['p']}), no [data-osd-step=pending] on it")
    b.ab("press", "Escape")
    time.sleep(1.5)
    after = json.loads(b.ev(STATE))
    out("  after Escape:", after)
    expect(24, not after["fs"], "Escape leaves present mode")
    b.judge(24, "present mode")
    # Row 25 (M30)
    HOOK = ("(window.__printFrames=null,window.print=function(){window.__printFrames=document.querySelectorAll("
            "'#os-print-root .os-print-frame').length;window.dispatchEvent(new Event('afterprint'));},'hooked')")
    for d in DECKS:
        b.nav(f"/s/{d}")
        out(f"  {d}: window.print replaced: {b.ev(HOOK)}")
        b.ab("press", "Meta+k")
        time.sleep(0.8)
        b.ab("keyboard", "type", "Export as PDF")
        time.sleep(0.5)
        menu = [l.strip() for l in b.ab("snapshot", "-i", "-c").splitlines() if "option" in l or "combobox" in l]
        out("  command menu:", menu[:3])
        expect(25, any('option "Export as PDF" [selected' in l for l in menu), f"{d}: 'Export as PDF' is the selected command")
        b.ab("press", "Enter")
        frames = None
        for _ in range(240):
            time.sleep(0.5)
            frames = b.ev("window.__printFrames")
            if frames is not None:
                break
        out(f"  {d}: stored print-frame count={frames}; page count from row 22={pages[d]}")
        expect(25, frames == pages[d], f"M30 {d}: print frames equal the page count")
        b.judge(25, f"Export as PDF, {d}")
    # Row 26 (M12)
    b.nav("/s/getting-started")
    expect(26, notes_page(b)[0] == 1, "getting-started page 1")
    closed_before = b.ab("snapshot", "-c")
    expect(26, len(closed_before) > 200 and "Connect an agent" not in closed_before,
           "before opening: a non-empty accessibility tree without the panel")
    b.ab("find", "role", "button", "click", "--name", "Open the agent panel")
    time.sleep(1.5)
    opened = b.ab("snapshot", "-c")
    expect(26, "Connect an agent" in opened and "Close agent panel" in opened,
           "positive control: the open panel is in the accessibility tree")
    panel = b.ev("(()=>{const c=[...document.querySelectorAll('button')].find(x=>x.getAttribute('aria-label')==='Close agent panel');"
                 "let p=c;while(p&&!(p.innerText||'').includes('Connect an agent'))p=p.parentElement;if(!p)return {found:false};"
                 "const t=p.innerText;return {found:true,text:t,notice:t.includes('The agent panel is disabled in open-slide.config.ts.'),"
                 "buttons:[...p.querySelectorAll('button')].map(x=>(x.getAttribute('aria-label')||x.innerText).trim()),"
                 "inputs:p.querySelectorAll('input,textarea,[contenteditable=\"\"],[contenteditable=true],[role=textbox]').length,"
                 "providers:['Claude Code','Codex'].filter(n=>t.includes(n))}})()")
    out("  open panel:", panel)
    expect(26, panel.get("found") and panel["notice"] and not any(x.lower() == "connect" for x in panel["buttons"])
           and panel["inputs"] == 0 and not panel["providers"], "M12 the disabled notice; no Connect button, provider card or input")
    b.ab("find", "role", "button", "click", "--name", "Close agent panel")
    time.sleep(1.5)
    after = b.ab("snapshot", "-c")
    vis = b.ev("(()=>{const c=[...document.querySelectorAll('button')].find(x=>x.getAttribute('aria-label')==='Close agent panel');"
               "if(!c)return {inDom:false,visible:false};const r=c.getBoundingClientRect();"
               "return {inDom:true,w:r.width,h:r.height,visible:r.width>0&&r.height>0&&c.offsetParent!==null}})()")
    out(f"  after closing: {vis}; tree length {len(after)}; 'Connect an agent' in tree: {'Connect an agent' in after}; "
        f"'Close agent panel' in tree: {'Close agent panel' in after}")
    expect(26, len(after) > 200 and not vis["visible"] and "Connect an agent" not in after and "Close agent panel" not in after,
           "M12 the panel is closed afterwards")
    b.judge(26, "agent panel")
    b.close()
    s.stop()
    run(f'cd "{REPO}" && git status --porcelain')


def rows_27_28():
    sc = add_copy("t0010-scaffold-copy")
    run(in_copy(sc, "pnpm install --frozen-lockfile"))
    run(in_copy(sc, "pnpm new:deck m24-check"))
    s = Server(in_copy(sc, "pnpm dev --port 5180"), node_env(), "dev server, scaffold copy")
    b = Browser("t0010-scaffold", f"http://localhost:{s.port}")
    b.nav("/s/m24-check")
    page, slide = notes_page(b), b.ev(SLIDE)
    out("  m24-check:", page, slide)
    expect(27, page[0] == 1 and shows_slide(slide), "M24 page 1 of the new deck shows its slide")
    b.judge(27, "m24-check page 1")
    f = os.path.join(sc, "slides/m24-check/index.tsx")
    original = open(f, "rb").read()
    before = sha256(f)
    lines = original.decode("utf-8").split("\n")
    last_import = max(i for i, l in enumerate(lines) if l.startswith("import "))
    lines.insert(last_import + 1, "const broken = ;")
    open(f, "w", encoding="utf-8").write("\n".join(lines))
    out(f"  inserted 'const broken = ;' as line {last_import + 2}, after the last import (line {last_import + 1}); sha256 before: {before}")
    n = 0
    for _ in range(40):
        n = b.ev("document.querySelectorAll('[data-osd-slide-error]').length")
        if n:
            break
        time.sleep(0.5)
    out("  error panel elements:", n, "text:",
        b.ev("(document.querySelector('[data-osd-slide-error]')||{innerText:''}).innerText.replace(/\\s+/g,' ').slice(0,120)"))
    expect(28, n >= 1, "M32 an element matching [data-osd-slide-error] appears")
    open(f, "wb").write(original)
    after = sha256(f)
    out(f"  line removed; sha256 after: {after}; identical: {before == after}")
    expect(28, before == after, "the file is restored byte for byte")
    time.sleep(1.5)
    b.nav("/s/m24-check")
    page, slide = notes_page(b), b.ev(SLIDE)
    out("  after reload:", page, slide)
    expect(28, page[0] == 1 and shows_slide(slide), "M32 after the fix and a reload, page 1 shows its slide")
    b.judge(28, "m24-check after the fix")
    b.close()
    s.stop()
    run(in_copy(sc, "git status --porcelain"))
    remove_copy(sc)


def rows_29_32():
    pc = add_copy("t0010-public-copy")
    run(in_copy(pc, "pnpm install --frozen-lockfile"))
    wf = subprocess.run(["git", "show", f"{B0}:.github/workflows/deploy-pages.yml"], cwd=REPO,
                        capture_output=True, text=True, check=True).stdout
    body = wf.split("- name: Filter to allowlisted decks", 1)[1].split("run: |\n", 1)[1]
    script = []
    for line in body.split("\n"):
        if line.startswith("          ") or line == "":
            script.append(line[10:])
        else:
            break
    filt = os.path.join(TMP, "filter.sh")
    open(filt, "w").write("\n".join(script).rstrip() + "\n")
    out("filter script, the run: of step 'Filter to allowlisted decks' at B0:\n" + open(filt).read().rstrip())
    gho = os.path.join(TMP, "github_output.txt")
    open(gho, "w").close()
    run(in_copy(pc, f'GITHUB_OUTPUT="{gho}" bash -eo pipefail "{filt}"', guarded=True))
    out("GITHUB_OUTPUT:", open(gho).read().strip())
    run(in_copy(pc, "OSD_BASE=/ pnpm build"))
    run(in_copy(pc, "cp dist/index.html dist/404.html"))
    r = run(in_copy(pc, "ls -d slides/*/"))
    expect(29, r.stdout.split() == ["slides/ctf-competition-practice/"], "M27 only the public deck remains after the filter")
    r = run(in_copy(pc, f"grep -rF -l '{TITLES['ctf-competition-practice']}' dist/"), check=False)
    expect(29, r.returncode == 0 and r.stdout.strip(), "M27 positive control: the public deck title is found in dist/")
    for d in PRIVATE:
        r = run(in_copy(pc, f"grep -rF -l '{TITLES[d]}' dist/"), check=False)
        expect(29, r.returncode == 1 and not r.stdout.strip(), f"M27 the private title of {d} is in no file of dist/")
    s = Server(in_copy(pc, "pnpm preview"), node_env(), "pnpm preview, public copy")
    b = Browser("t0010-public", f"http://localhost:{s.port}")
    # Row 30 (M25)
    b.nav("/")
    links = json.loads(b.ev("JSON.stringify([...new Set([...document.querySelectorAll('a[href]')]"
                             ".map(a=>a.getAttribute('href')).filter(h=>/^\\/s\\/[^/?#]+$/.test(h)))].sort())"))
    out("public home deck links:", links)
    expect(30, links == ["/s/ctf-competition-practice"], "M25 the public home page renders and lists the public deck")
    b.judge(30, "public home page")
    b.nav("/s/ctf-competition-practice")
    slide = b.ev(SLIDE)
    out("  public deck:", slide)
    expect(30, shows_slide(slide), "M25 the public deck shows its slide")
    b.judge(30, "public deck")
    b.nav("/s/ctf-competition-practice/embed")
    p1 = position(b)
    b.ab("press", "ArrowRight")
    time.sleep(1)
    p2 = position(b)
    out(f"  embed position before {p1}, after the right-arrow key {p2}")
    expect(30, p1[0] == 1 and p2 == (2, p1[1]), "M25 the embed renders on page 1 and the right-arrow key advances it to page 2")
    b.judge(30, "public embed")
    # Row 31 (M26)
    for d in PRIVATE:
        b.nav(f"/s/{d}/embed", settle=0)
        loaded = time.monotonic()
        time.sleep(10)
        text = b.ev("document.body.innerText")
        out(f"  /s/{d}/embed, {time.monotonic() - loaded:.1f} s after load: {text!r}")
        expect(31, all(TITLES[p] not in text for p in PRIVATE), f"M26 the {d} embed holds neither private deck title")
    # Row 32 (M31)
    b.nav("/themes")
    text = b.ev("document.body.innerText")
    listed = b.ev("!!document.querySelector('[aria-label=\"Open theme FHSH AiSP × ISIP.hs Universal\"]')")
    out(f"  /themes: theme card listed: {listed}; private titles present: {[p for p in PRIVATE if TITLES[p] in text]}")
    expect(32, listed and all(TITLES[p] not in text for p in PRIVATE), "M31 /themes renders the theme card and no private title")
    b.judge(32, "public /themes")
    b.nav("/themes/fhsh-isiphs-universal")
    text = b.ev("document.body.innerText")
    preview = b.ev("(()=>{const pv=document.querySelector('[aria-label=\"Theme preview\"]');return pv?pv.innerText.replace(/\\s+/g,'').length:0})()")
    out(f"  /themes/fhsh-isiphs-universal: preview text chars {preview}; public deck title present (positive control): "
        f"{TITLES['ctf-competition-practice'] in text}; private titles present: {[p for p in PRIVATE if TITLES[p] in text]}; "
        f"shows slides/fhsh-isiphs-demo/index.tsx (accepted, S3): {'slides/fhsh-isiphs-demo/index.tsx' in text}")
    expect(32, preview > 0 and TITLES["ctf-competition-practice"] in text and all(TITLES[p] not in text for p in PRIVATE),
           "M31 the theme page renders its preview, names the public deck and no private deck")
    b.judge(32, "public /themes/fhsh-isiphs-universal")
    b.close()
    s.stop()
    remove_copy(pc)


def rows_33_34():
    r1 = run(f'cd "{REPO}" && git diff {B0} HEAD -- slides/')
    r2 = run(f'cd "{REPO}" && git status --porcelain -- slides/')
    expect(33, r1.stdout == "" and r2.stdout == "", "M29 slides/ unchanged since B0 and clean")
    r = subprocess.run(["git", "worktree", "list", "--porcelain"], cwd=REPO, capture_output=True, text=True, check=True)
    paths = [l.split(" ", 1)[1] for l in r.stdout.splitlines() if l.startswith("worktree ")]
    inside = [p for p in paths if os.path.realpath(p).startswith(TMP + os.sep)]
    out(f"$ git worktree list --porcelain   -> {len(paths)} worktrees; under <tmp>: {inside or 'none'}")
    expect(34, not inside, "M37 git worktree list holds no scratch copy")


def main():
    started = time.time()
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    out(f"T-0010 driver v4; driver sha256 {sha256(os.path.abspath(__file__))}; repo HEAD {head}")
    run(f'cd "{REPO}" && git status --porcelain && node -v && pnpm -v')
    out(f"agent-browser: {subprocess.run([AB, '--version'], capture_output=True, text=True).stdout.strip()}")
    procs = subprocess.run(["pgrep", "-fl", "open-slide"], capture_output=True, text=True).stdout.strip()
    out(f"open-slide processes before the run: {procs or 'none'}")
    if procs:
        raise Stop("an open-slide process is already running")
    if os.listdir(TMP):
        raise Stop("<tmp> is not empty")
    rows_10_11()
    rows_12_18()
    row_19()
    row_20()
    out("switch gate: rows 10, 14, 15, 16, 17 and 18 passed in this run")
    rows_21_26()
    rows_27_28()
    rows_29_32()
    rows_33_34()
    out(f"driver finished in {time.time() - started:.0f} s: every check passed")


if __name__ == "__main__":
    try:
        main()
    except BaseException as e:
        out(f"STOPPED: {type(e).__name__}: {e}")
        for s in list(SERVERS):
            s.stop()
        for b in list(BROWSERS):
            b.close()
        for c in list(COPIES):
            try:
                remove_copy(c)
            except BaseException as err:
                out(f"could not remove scratch copy {c}: {err}")
        sys.exit(1)

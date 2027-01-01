#!/usr/bin/env python3
"""Settings as a page: nothing listed twice, nothing silently dead,
and a sheet you can see the window through.

He opened Settings and found two sections called "The address bar",
one after the other. Underneath that were worse things of the same
kind: two different switches sharing one id, so one of them was never
found and never did anything; a never-sleep list and a screen-awake
switch sharing one config key, so the switch wiped the list; and a
"Browsing" section that had grown into a dumping ground of 23 panels
while "Downloads" held two rows.

So this measures the page itself -- the file, the rail it builds, and
the behaviour behind the two switches that collided -- rather than how
it looks."""
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

os.environ["QT_QPA_PLATFORM"] = "offscreen"
os.environ["BROWSER_NO_LIB_CHECK"] = "1"
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "tests"))

import harness as H  # noqa: E402
B = H.boot()

fails = []


def check(what, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + what
          + (("  <" + str(detail) + ">") if detail != "" else ""))
    if not ok:
        fails.append(what)


def settings_view(win):
    pane = getattr(win, "_settings_pane", None)
    if pane is None:
        pane = (getattr(win, "_panes", None) or {}).get("settings")
    return None if pane is None else pane.view


PAGE = Path(B.APP_DIR / "settings.html").read_text(encoding="utf-8")
START = Path(B.APP_DIR / "start.html").read_text(encoding="utf-8")

app = H.app()
B.CONFIG_FILE.write_text(json.dumps({"translateLang": "en"}))
win = B.Browser()
win.resize(1100, 760)
win.show()
H.spin(400)


print("\n(1) nothing in the file is there twice")
ids = re.findall(r'\bid="([^"]+)"', PAGE)
dup = sorted(k for k, n in Counter(ids).items() if n > 1)
check("every element with an id has it to itself", not dup,
      ", ".join(dup[:6]) + ((" +%d more" % (len(dup) - 6)) if len(dup) > 6
                            else ""))
check("...and there are plenty of them to get wrong", len(ids) > 900,
      len(ids))

sections = re.findall(r'<section ([^>]*)>\s*<h2[^>]*>(.*?)</h2>', PAGE, re.S)
names = [re.sub(r"<[^>]+>", "", title).strip() for _, title in sections]
twice = sorted(k for k, n in Counter(names).items() if n > 1)
check("no two sections carry the same name", not twice, twice)
check("...across the whole rail", len(names) >= 20, len(names))

blocks = re.findall(r'<div class="panel">.*?(?=<div class="panel">|</section>)',
                    PAGE, re.S)
heads = [re.search(r'<h2 class="sub"[^>]*>(.*?)</h2>', b, re.S) for b in blocks]
titles = [re.sub(r"<[^>]+>", "", m.group(1)).strip() for m in heads if m]
pairs = Counter(titles)
# a card title may legitimately repeat in two different sections ("The
# address bar" names both the section and its first card); what must not
# happen is the same card twice in the same section
same = []
for m in re.finditer(r'<section [^>]*>.*?</section>', PAGE, re.S):
    body = m.group(0)
    here = [re.sub(r"<[^>]+>", "", t).strip() for t in
            re.findall(r'<h2 class="sub"[^>]*>(.*?)</h2>', body, re.S)]
    same += [k for k, n in Counter(here).items() if n > 1]
check("and no section repeats a card of its own", not same, same)


print("\n(2) the switches that used to share an id")
check("the perf switch and the video switch are two elements",
      PAGE.count('id="perfpausehidden"') == 1
      and PAGE.count('id="pausehidden"') == 1,
      PAGE.count('id="pausehidden"'))
check("...and each writes where it belongs: one into perf, one on its own",
      '["perfpausehidden", "pauseHidden"]' in PAGE
      and 'bindSwitch("pausehidden", "pauseHidden")' in PAGE)
check("the never-sleep list and the screen-awake switch are two elements",
      PAGE.count('id="keepawake"') == 1
      and PAGE.count('id="screenawake"') == 1)
check("...and the switch writes its own key",
      'bindSwitch("screenawake", "screenAwake")' in PAGE
      and 'bindSwitch("keepawake"' not in PAGE)


print("\n(3) and what that collision did to the config")
win.config["keepAwake"] = ["music.amazon.de"]
win.config["screenAwake"] = True
check("the screen-awake switch leaves the never-sleep list alone",
      win.keep_awake_sites() == ["music.amazon.de"],
      win.keep_awake_sites())
check("...and the list leaves the switch alone",
      win.config.get("screenAwake") is True)
old = {"keepAwake": True}
B._migrate_awake_config(old)
check("a config from before the split hands the boolean over",
      old.get("screenAwake") is True and old.get("keepAwake") == [], old)
keep = {"keepAwake": ["discord.com"]}
B._migrate_awake_config(keep)
check("...and a list is left exactly as it was",
      keep["keepAwake"] == ["discord.com"] and "screenAwake" not in keep,
      keep)


print("\n(4) every section says what it is, in both languages")
# the shelves of the rail, read off the page's own list
cats = re.search(r'const CATS = \[(.*?)\];', PAGE, re.S).group(1)
GROUPS = {m.group(1): m.group(2) for m in
          re.finditer(r'\["(\w+)", "(\w+)", "[^"]*"\]', cats)}
check("the rail has more than the four shelves it had",
      len(GROUPS) >= 8, sorted(GROUPS))
missing_cat = [k for k, key in GROUPS.items()
               for lang in ("en", "de")
               if key not in B.UI_STRINGS[lang]]
check("...each named in English and German", not missing_cat, missing_cat)
used = set(re.findall(r'<section [^>]*data-group="([^"]+)"', PAGE))
check("...and every one of them has sections on it",
      used == set(GROUPS), sorted(used ^ set(GROUPS)))
bad = []
for attrs, title in sections:
    desc = re.search(r'data-desc="([^"]+)"', attrs)
    group = re.search(r'data-group="([^"]+)"', attrs)
    name = re.sub(r"<[^>]+>", "", title).strip()
    if not desc or not group:
        bad.append(name + ": no group or no description")
        continue
    for lang in ("en", "de"):
        if desc.group(1) not in B.UI_STRINGS[lang]:
            bad.append("%s: %s missing in %s" % (name, desc.group(1), lang))
    if group.group(1) not in GROUPS:
        bad.append(name + ": unknown group " + group.group(1))
check("each one has a group and a line that is written in en and de",
      not bad, bad[:4])

label_map = re.findall(r'\bt_(\w+):"(\w+)"', PAGE)
known = {"t_" + a for a, _ in label_map}
heads = set(re.findall(r'<h2[^>]*id="(t_[^"]+)"', PAGE))
# the map is the only thing that translates a heading: an id missing
# from it stays in English however the browser is set
unmapped = sorted(h for h in heads if h not in known)
check("and every heading is in the map that translates it",
      not unmapped, unmapped[:5])
missing = sorted({key for _, key in label_map
                  if key not in B.UI_STRINGS["en"]})
check("...and every string it maps to is defined", not missing,
      missing[:5])


print("\n(5) the sections hold what their names promise")
def section_of(panel_title):
    for m in re.finditer(r'<section [^>]*>\s*<h2[^>]*>(.*?)</h2>(.*?)</section>',
                         PAGE, re.S):
        if re.search(r'<h2 class="sub"[^>]*>%s</h2>' % re.escape(panel_title),
                     m.group(2)):
            return re.sub(r"<[^>]+>", "", m.group(1)).strip()
    return ""


check("the tab strip's own settings sit under Tabs",
      section_of("How wide tabs are") == "Tabs",
      section_of("How wide tabs are"))
check("the click on a tab is offered once, with the other tab settings",
      PAGE.count('id="tabdouble"') == 1
      and section_of("Double-click on a tab") == "Tabs",
      section_of("Double-click on a tab"))
check("video and sound have a section instead of a corner of Browsing",
      section_of("Video and sound") == "Video and sound",
      section_of("Video and sound"))
keys_group = re.findall(r'<section data-group="keys"[^>]*>\s*<h2[^>]*>(.*?)</h2>',
                        PAGE)
check("the keyboard shortcuts sit with the keys, on a page of their own",
      keys_group == ["Keys and the mouse", "Keyboard shortcuts"], keys_group)
check("downloads are one section, not two",
      names.count("Downloads") == 1 and "More about downloads" not in names,
      [n for n in names if "ownload" in n])
browsing = re.search(r'<section [^>]*data-desc="descBrowsing".*?</section>',
                     PAGE, re.S).group(0)
check("and Browsing is no longer where everything was tipped",
      len(re.findall(r'<div class="panel">', browsing)) <= 6,
      len(re.findall(r'<div class="panel">', browsing)))


print("\n(6) you can see the window through it")
css = PAGE.split("</style>")[0]
check("the rail, the search strip and the cards are not solid slabs",
      css.count("backdrop-filter") >= 3
      and "rgba(13, 13, 18, .58)" in css, css.count("backdrop-filter"))
check("the glass look takes the page itself down to see-through",
      ':root[data-look="glass"] body' in css)
check("...and the flat look keeps its square, quiet shapes",
      ':root[data-look="flat"] .panel' in css)
# the painter swaps a literal rgb triple for the theme's and keeps the
# alpha; a colour that is not one of its literals would stay Mocha in
# all 113 other palettes
known_rgb = {tuple(int(lit[i:i + 2], 16) for i in (1, 3, 5))
             for lit in B.THEME_SOURCE.values()}
off = []
for m in re.finditer(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)', css):
    if tuple(int(g) for g in m.groups()) not in known_rgb:
        off.append(m.group(0))
check("and every see-through colour is one the painter can repaint",
      not off, sorted(set(off))[:4])


print("\n(7) one of our own pages lets the window through")
win.apply_look("glass", save=False)
# custom shortcuts saved earlier, for the editor check further down
_acts = [e for e in win.actions_list() if e.get("key")]
_keep = {_acts[0]["id"]: "Ctrl+Alt+Shift+1", _acts[1]["id"]: "Ctrl+Alt+Shift+2"}
win.config["shortcuts"] = dict(_keep)
# settings the page used never to be sent, with real values in them
win.config.update({
    "adBlock": True, "httpsOnly": True, "notesFolder": "/tmp/setpage-notes",
    "countdowns": [{"name": "exam", "t": 4102444800}],
    "sessionSites": {"work.example": "work"}, "spellLangs": ["en", "de"],
    "chatHide": "spoiler\nleak", "blockHosts": ["ads.example"],
    "tabWidth": "fixed", "snippetsText": ";a=b", "spoilerShield": True,
    "pauseForCalls": True, "urlRules": "x.example -> block"})
win.config["gpuAsk"] = True
win.open_settings()
H.spin(2500)
view = settings_view(win)
check("Settings opens", view is not None)
if view is not None:
    page = view.page()

    def _answers():
        # Settings, filled from this big config under a CPU quota, can be
        # busy past one js() timeout: the checks wait until it answers
        try:
            return H.js(view, "document.readyState",
                        B.MAIN_WORLD_ID) == "complete"
        except AssertionError:
            return False
    H.wait_for(_answers, 30000)
    check("under glass the engine paints no base behind it",
          page.backgroundColor().alpha() == 0,
          page.backgroundColor().name())
    check("...and the page is told which look it is in",
          H.js(view, "document.documentElement.getAttribute('data-look')",
               B.MAIN_WORLD_ID) == "glass")
    win.apply_look("classic", save=False)
    H.spin(600)
    check("and back in a solid look it is solid again",
          page.backgroundColor().alpha() == 255,
          page.backgroundColor().alpha())
    check("...which the page hears about too",
          H.js(view, "document.documentElement.getAttribute('data-look')",
               B.MAIN_WORLD_ID) == "classic")


print("\n(8) the rail it actually builds")
if view is not None:
    rail = H.js(view, """(function () {
      var out = [];
      var btns = document.querySelectorAll('#sidebar button');
      for (var i = 0; i < btns.length; i++)
        out.push(btns[i].textContent.trim());
      return JSON.stringify(out);
    })()""", B.MAIN_WORLD_ID)
    rows = json.loads(rail or "[]")
    check("every section has a button", len(rows) >= 20, len(rows))
    again = sorted(k for k, n in Counter(rows).items() if n > 1)
    check("and no name is on it twice", not again, again)
    check("...including the one he photographed",
          rows.count("The address bar") == 1, rows)
    check("and every name on it is in the language he chose",
          all(not re.search(r"^t_|^[a-z]+[A-Z]", row) for row in rows), rows)


print("\n(9) carry on is gone, not hidden")
if view is not None:
    check("every part of Settings draws with real values in it",
          H.js(view, "document.getElementById('drawfail').classList"
                     ".contains('on')") is False,
          H.js(view, "document.getElementById('drawfail').textContent"))
    check("...and shows what is saved",
          H.js(view, "document.getElementById('adblock').checked") is True
          and H.js(view, "document.getElementById('notesfolder').value")
          == "/tmp/setpage-notes"
          and H.js(view, "document.getElementById('spoilershield').checked")
          is True,
          (H.js(view, "document.getElementById('adblock').checked"),
           H.js(view, "document.getElementById('notesfolder').value")))
    # editing one shortcut keeps every other custom one
    H.js(view, """(function (keep) {
      var rows = document.querySelectorAll('#keyseditor .wrow');
      var acts = window._keyActions || [], input = null;
      for (var i = 0; i < acts.length && i < rows.length; i++) {
        if (keep.indexOf(acts[i].id) < 0) {
          input = rows[i].querySelector('input'); break;
        }
      }
      if (!input) return 'none';
      input.value = 'Ctrl+Alt+Shift+3';
      input.dispatchEvent(new Event('change'));
      return 'changed';
    })(%s)""" % json.dumps(list(_keep)))
    H.spin(400)
    _now = win.config.get("shortcuts") or {}
    check("changing one shortcut keeps the ones he set before",
          all(_now.get(k) == v for k, v in _keep.items()) and len(_now) >= 3,
          _now)
    # a cleared shortcut is no key: its default is free for another
    _sc_before = dict(win.config.get("shortcuts") or {})
    _freed = H.js(view, """(function (keep) {
      var rows = document.querySelectorAll('#keyseditor .wrow');
      var acts = window._keyActions || [], pick = [];
      for (var i = 0; i < acts.length && i < rows.length; i++) {
        if (keep.indexOf(acts[i].id) < 0 && acts[i].default
            && acts[i].key === acts[i].default) pick.push(i);
        if (pick.length == 2) break;
      }
      if (pick.length < 2) return 'none';
      var a = rows[pick[0]].querySelector('input');
      var b = rows[pick[1]].querySelector('input');
      a.value = ''; a.dispatchEvent(new Event('change'));
      b.value = acts[pick[0]].default; b.dispatchEvent(new Event('change'));
      return JSON.stringify({a: acts[pick[0]].id, b: acts[pick[1]].id,
                             key: acts[pick[0]].default,
                             ph: a.placeholder, bval: b.value});
    })(%s)""" % json.dumps(list(_keep)))
    H.spin(400)
    try:
        _fr = json.loads(_freed)
    except (TypeError, ValueError):
        _fr = {}
    _sc = win.config.get("shortcuts") or {}
    check("a cleared shortcut frees its default key for another action",
          _fr and _sc.get(_fr["a"]) == "" and _sc.get(_fr["b"]) == _fr["key"]
          and _fr["bval"] == _fr["key"], (_freed, _sc))
    check("...and the cleared box does not show the default as if bound",
          _fr and _fr["ph"] == "\u2014", _freed)
    win.config["shortcuts"] = _sc_before
    win.save_config(quiet=True)
    _ew = H.js(view, """(function () {
            var el = document.getElementById('expirywarn');
            el.value = '0'; el.dispatchEvent(new Event('change'));
            return el.value; })()""")
    H.wait_for(lambda: win.config.get("expiryWarn") == 1, 4000)
    check("a zero for expiry warning becomes the minimum, not a hidden default",
          _ew == "1" and win.config.get("expiryWarn") == 1,
          (_ew, win.config.get("expiryWarn")))
    win.config.pop("expiryWarn", None)
    win.save_config(quiet=True)
    # two curated flags ticked one after the other are both kept
    win.config["safeFlags"] = []
    _nflags = H.js(view, """(function () {
      var boxes = document.querySelectorAll('#safeflags input[type=checkbox]');
      if (boxes.length < 2) return boxes.length;
      boxes[0].checked = true; boxes[0].dispatchEvent(new Event('change'));
      boxes[1].checked = true; boxes[1].dispatchEvent(new Event('change'));
      return 2; })()""")
    H.spin(400)
    check("the ask-which-card switch shows what is saved",
          H.js(view, "document.getElementById('gpuask').checked") is True)
    check("ticking two curated flags keeps both",
          _nflags == 2 and len(win.config.get("safeFlags") or []) == 2,
          (_nflags, win.config.get("safeFlags")))
    win.config["safeFlags"] = []
check("the browser no longer works out where he left off",
      not hasattr(win, "continue_where"))
extras = json.loads(win.bridge.startExtras())
check("the start page is not offered the row any more",
      "continue" not in extras, sorted(extras))
check("...and does not draw one", "startCarryOn" not in START)
check("no string is left behind in either language",
      all("startCarryOn" not in B.UI_STRINGS[lang] for lang in ("en", "de")))
check("and the switch that offered it is out of Settings",
      "startcontinue" not in PAGE and "startContinue" not in PAGE)
check("...while the row beside it still works",
      "recent" in extras, sorted(extras))


print("")
if fails:
    print("FAILED (%d): %s" % (len(fails), "; ".join(fails[:8])))
else:
    print("all good")
# the Settings pane goes down before the process does: left open through
# interpreter teardown it takes the engine with it now and then, which
# reads as a failed suite with every check already passed (exit 139,
# "all good" printed right above it)
try:
    win.close_settings()
    H.spin(300)
except Exception:
    pass
app.quit()
sys.stdout.flush()
os._exit(1 if fails else 0)

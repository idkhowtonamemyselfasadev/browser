#!/usr/bin/env python3
"""A tab that reloads itself, the way back to the last tab, F3, and
timers typed into the address bar.

The self-reloading tab is the one that can do harm, so most of this is
about when it must NOT reload: over typed text, over a playing video,
and never by sending a form a second time. The server counts what it was
asked, because "the page looks the same" is also what a reload looks
like.

Offscreen, scratch data, a local server."""
import http.server
import json
import os
import sys
import threading
import time
from pathlib import Path

os.environ["QT_QPA_PLATFORM"] = "offscreen"
os.environ["BROWSER_NO_LIB_CHECK"] = "1"
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "tests"))

import harness as H  # noqa: E402
B = H.boot()
from PyQt6.QtCore import QEvent, Qt, QUrl  # noqa: E402
from PyQt6.QtGui import QKeyEvent  # noqa: E402
from PyQt6.QtTest import QTest  # noqa: E402
from PyQt6.QtWidgets import QApplication  # noqa: E402

fails = []


def check(what, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + what
          + (("  <" + str(detail) + ">") if detail != "" else ""))
    if not ok:
        fails.append(what)


print("\n(1) what counts as a timer")
for text, want in {
        "timer 10": (600, ""), "timer 90s": (90, ""),
        "timer 10m tea": (600, "tea"), "timer 10 tea": (600, "tea"),
        "timer 1h30m": (5400, ""), "timer 1h30": (5400, ""),
        "timer 1 h 30 min pizza dough": (5400, "pizza dough"),
        "Wecker 5 Minuten Nudeln": (300, "Nudeln"),
        "timer 1,5h": (5400, ""), "countdown 45 sec": (45, ""),
        "timer 10 2 eggs": (600, "2 eggs"),
        # searches, which stay searches
        "timer": None, "timer for eggs": None, "egg timer 10": None,
        "timer 3d printer": None, "timer 0": None, "timer 25h": None,
        "timers 10": None, "": None}.items():
    got = B.bar_timer(text)
    check("%r" % text, got == want, got)
check("lengths read well",
      [B.span_text(n) for n in (45, 600, 5400, 90)]
      == ["45 s", "10 min", "1 h 30 min", "1 min 30 s"])

hits = []


class Server(http.server.BaseHTTPRequestHandler):
    PAGES = {
        "/plain": "<title>Plain</title><body style='height:5000px'>needle "
                  "<p>needle <p>needle",
        "/other": "<title>Other</title>other",
        "/third": "<title>Third</title>third",
        "/box": "<title>Box</title><input id=i style='position:fixed;"
                "left:20px;top:20px;width:200px;height:30px'>"
                "<input id=filled><script>filled.value='by script'</script>",
        "/form": "<title>Form</title><form method=post action=/sent>"
                 "<input type=hidden name=a value=1></form>",
    }

    def answer(self):
        hits.append((self.command, self.path))
        size = int(self.headers.get("Content-Length") or 0)
        self.rfile.read(size)
        body = self.PAGES.get(self.path, "<title>Sent</title>ok").encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    do_GET = do_POST = answer

    def log_message(self, *_a):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Server)
threading.Thread(target=server.serve_forever, daemon=True).start()
PORT = server.server_address[1]


def url(path, host="127.0.0.1"):
    return "http://%s:%d%s" % (host, PORT, path)


def count(path, how="GET"):
    return hits.count((how, path))


def until(ask, ms=5000):
    end = time.time() + ms / 1000
    while time.time() < end and not ask():
        H.spin(50)
    return bool(ask())


def js(view, code):
    box = []
    view.page().runJavaScript(code, B.APP_WORLD_ID, box.append)
    until(lambda: box)
    return box[0] if box else "<no answer>"


app = H.app()
B.CONFIG_FILE.write_text(json.dumps(
    {"translateLang": "en", "searchSuggestions": False,
     "desktopNotify": False}))
win = B.Browser()
win.resize(1100, 760)
win.show()
win.activateWindow()
H.spin(400)


def open_tab(path):
    view = win.new_tab(url=None)
    H.load(view, url(path))
    return view


def tick(view, wait=1200):
    """One turn of the clock, without waiting the real seconds."""
    win._auto_reload_tick(view)
    H.spin(wait)


a = open_tab("/plain")
b = open_tab("/other")
c = open_tab("/third")

print("\n(2) back to the last tab")
win.tabs.setCurrentWidget(a)
H.spin(50)
win.tabs.setCurrentWidget(c)
H.spin(50)
win.goto_last_tab()
check("to the one before", win.current() is a)
win.goto_last_tab()
check("and back again", win.current() is c)
win.config["mruTabs"] = True
win.cycle_recent(1)
win.goto_last_tab()
check("in the middle of a Ctrl+Tab round too", win.current() is c)
win.config["mruTabs"] = False

print("\n(3) the tab reloads itself")
win.tabs.setCurrentWidget(a)
check("our own pages are not offered it",
      not win._can_auto_reload(win.new_tab()))
win.tabs.setCurrentWidget(a)
rows = [x.text() for x in win.auto_reload_menu(view=a).actions()]
check("the menu: off and six lengths", len(rows) == 7, rows)
win.set_auto_reload(5, a)
label = win.tabs.tabText(win.tabs.indexOf(a))
check("the strip shows it", label.startswith("\u21bb "), label)
check("the mark is not part of the title",
      win._tab_title(win.tabs.indexOf(a)) == "Plain")
n = count("/plain")
js(a, "window.scrollTo(0, 900)")
H.spin(200)
check("by its own clock", until(lambda: count("/plain") == n + 1, 8000),
      count("/plain") - n)
H.spin(600)
check("the place on the page is kept", js(a, "window.scrollY") == 900,
      js(a, "window.scrollY"))
before = len(win.history)
win.tabs.setCurrentWidget(b)
n = count("/plain")
tick(a)
check("behind another tab too", count("/plain") == n + 1)
check("with no 'loaded' mark each time",
      "\u2713" not in win.tabs.tabText(win.tabs.indexOf(a)),
      win.tabs.tabText(win.tabs.indexOf(a)))
check("with no new history entries", len(win.history) == before,
      (before, len(win.history)))
check("it is not put to sleep", win.sleep_tab(a) is False)
a_timer = a._auto_reload_timer
win.set_auto_reload(0, a)
check("off stops the clock and takes the mark away",
      not a_timer.isActive()
      and "\u21bb" not in win.tabs.tabText(win.tabs.indexOf(a)))

print("\n(4) not over typed text")
box = open_tab("/box")
win.set_auto_reload(60, box)
n = count("/box")
tick(box)
check("text a script filled in does not count", count("/box") == n + 1)
js(box, "document.getElementById('i').focus()")
box.setFocus()
H.spin(200)
target = box.focusProxy() or box
for kind in (QEvent.Type.KeyPress, QEvent.Type.KeyRelease):
    QApplication.sendEvent(target, QKeyEvent(
        kind, Qt.Key.Key_H, Qt.KeyboardModifier.NoModifier, "h"))
H.spin(300)
check("(the key reached the page)",
      js(box, "document.getElementById('i').value") == "h")
n = count("/box")
tick(box)
check("waits while the box is being typed in", count("/box") == n)
js(box, "document.activeElement.blur()")
tick(box)
check("and after it was left, with the text still there", count("/box") == n)
js(box, "document.getElementById('i').value = ''")
tick(box)
check("reloads again once it is empty", count("/box") == n + 1)

print("\n(5) a form is never sent twice")
form = open_tab("/form")
form.page().runJavaScript("document.forms[0].submit()")
check("(sent once)", until(lambda: count("/sent", "POST") == 1))
H.spin(600)
win.set_auto_reload(60, form)
tick(form)
check("the answer page is asked for, not sent again",
      (count("/sent", "POST"), count("/sent")) == (1, 1),
      (count("/sent", "POST"), count("/sent")))
tick(form)
check("nor the time after", count("/sent", "POST") == 1)

print("\n(6) it ends when the tab goes to another site")
win.set_auto_reload(60, b)
H.load(b, url("/plain"))
H.spin(100)
check("the same site keeps it", win.auto_reload_of(b) == 60)
H.load(b, url("/plain", "localhost"))
H.spin(100)
check("another site ends it", win.auto_reload_of(b) == 0)

print("\n(7) closing a tab that reloads itself")
win.set_auto_reload(5, box)
n = count("/box")
said, flash = [], win.flash
win.flash = lambda text, *a, **k: (said.append(text), flash(text, *a, **k))
win.close_tab(win.tabs.indexOf(box))
H.spin(6000)
check("nothing goes on reloading", count("/box") == n, count("/box") - n)
check("and closing it says nothing about reloading",
      not any("reload" in one for one in said), said)

print("\n(7b) into a window of its own")
win.flash = flash
win.set_auto_reload(60, b)
other = win.move_tab_to_window(win.tabs.indexOf(b))
until(lambda: not getattr(other.current(), "_replaying_trail", True))
H.spin(1500)
check("it goes on reloading there",
      other.auto_reload_of(other.current()) == 60)
other.close()
H.spin(200)

print("\n(8) F3")
win.tabs.setCurrentWidget(c)
H.load(c, url("/plain"))
win.find_again(1)
check("with nothing searched yet it opens the bar",
      win._findbar is not None and win._findbar.isVisible())
bar = win._findbar
bar.input.setText("needle")
bar.search(0, restart=True)
until(lambda: bar.count.text() == "1/3")
win.find_again(1)
check("next", until(lambda: bar.count.text() == "2/3"), bar.count.text())
win.find_again(-1)
check("previous", until(lambda: bar.count.text() == "1/3"), bar.count.text())
bar.dismiss()
win.find_again(1)
check("closed, it comes back with the last search",
      bar.isVisible() and until(lambda: bar.count.text().endswith("/3")),
      bar.count.text())
bar.dismiss()

print("\n(9) a timer from the address bar")
win.config["timers"] = []
rows = win._own_suggestions("timer 1s tea")
row = next((r for r in rows if "tea" in r), "")
check("there is a row for it", bool(row), rows)
win.urlbar.setText(row)
win._navigate()
win._navigate()
check("one timer, though Enter arrives twice", len(win.timers()) == 1,
      win.timers())
check("it goes off on the second, not at the next twenty",
      until(lambda: not win.timers(), 3500), win.timers())
check("a search for a timer has no such row",
      not any("\u23f2" in r for r in win._own_suggestions("timer for eggs")))

print("\n(10) the keys")
keys = {}
for entry in win.actions_list():
    keys.setdefault(entry["key"], []).append(entry["id"])
for key, who in (("F3", "findnext"), ("Shift+F3", "findprev"),
                 ("Ctrl+G", "findnext2"), ("Alt+Q", "lasttab")):
    check("%s has one owner" % key, keys.get(key) == [who], keys.get(key))
check("every new action has a name",
      all(win._ui_str(e["str"]) != e["str"] for e in win.actions_list()
          if e["id"] in ("lasttab", "findnext", "findprev", "autoreload",
                         "reloadall")))

print()
print("FAILED: %d" % len(fails) if fails else "all green")
for one in fails:
    print("  -", one)
sys.stdout.flush()
os._exit(1 if fails else 0)

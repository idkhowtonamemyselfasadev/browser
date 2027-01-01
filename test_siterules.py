#!/usr/bin/env python3
"""Three switches nothing was joined to, driven through the real engine.

  * a certificate the engine turns down is put to him, the kept answer is
    used the next time, and the switch for his own network answers alone
  * "Always open this site privately" really opens it in a private tab
  * a start says which privacy switches changed since the last one

Each had its own half tested and nothing joining it to a page that loads
or a window that opens, which is how none of them worked. Offscreen, scratch data, and two
servers on this machine.
"""
import http.server
import json
import os
import shutil
import ssl
import subprocess
import sys
import threading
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


app = H.app()
srv = H.Server({"/a": "<title>here</title>a", "/b": "<title>there</title>b"})
config = (json.loads(B.CONFIG_FILE.read_text())
          if B.CONFIG_FILE.exists() else {})
config.update({"privacySnapshot": [], "guardGpc": True})
B.CONFIG_FILE.write_text(json.dumps(config))
win = B.Browser()
said = []
flash = win.flash
win.flash = lambda text, *a, **k: (said.append(text), flash(text, *a, **k))[1]
win.resize(1000, 700)
win.show()
H.spin(400)

Yes, No = (B.QMessageBox.StandardButton.Yes, B.QMessageBox.StandardButton.No)
asked = []
answer = [No]
real_question = B.QMessageBox.question
B.QMessageBox.question = lambda *a, **k: (asked.append(a[1]), answer[0])[1]


def title_after(url, private=False, want=None, ms=6000):
    """Open an address in a tab of its own, and what it shows."""
    view = win.new_tab(url=url, private=private)
    done = []
    view.loadFinished.connect(done.append)
    H.wait_for(lambda: bool(done) or view.title() == want, ms)
    H.spin(300)
    return view


print("(1) a certificate the engine turns down")
if shutil.which("openssl") is None:
    print("  skip there is no openssl here to make a certificate with")
else:
    where = Path(H.DATA) / "cert"
    where.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
         "-days", "2", "-subj", "/CN=127.0.0.1", "-addext",
         "subjectAltName=IP:127.0.0.1", "-keyout", str(where / "k.pem"),
         "-out", str(where / "c.pem")], check=True, capture_output=True)

    class Quiet(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            body = b"<title>secure</title>in"
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    class Server(http.server.ThreadingHTTPServer):
        def handle_error(self, request, address):
            pass          # a handshake the browser breaks off is the point

    tls = Server(("0.0.0.0", 0), Quiet)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(str(where / "c.pem"), str(where / "k.pem"))
    tls.socket = context.wrap_socket(tls.socket, server_side=True)
    threading.Thread(target=tls.serve_forever, daemon=True).start()
    secure = "https://127.0.0.1:%d/" % tls.server_address[1]

    view = title_after(secure)
    check("he is asked, once", len(asked) == 1, asked)
    check("...and no means the page does not load", view.title() != "secure",
          view.title())
    check("...and nothing is trusted", not win.certificate_exceptions())

    win.config["localhostCerts"] = True
    asked.clear()
    view = title_after(secure, want="secure")
    check("the switch for his own network lets it through, unasked",
          view.title() == "secure" and not asked, (view.title(), asked))
    win.config["localhostCerts"] = False

    # the engine remembers a yes for a jar until the browser closes, so
    # the question that is answered yes is asked in a private one
    answer[0] = Yes
    view = title_after(secure, private=True, want="secure")
    check("a yes loads the page", view.title() == "secure" and
          len(asked) == 1, (view.title(), asked))
    check("...and a private tab's yes is not written down",
          not win.certificate_exceptions(), win.certificate_exceptions())
    # a tab closed while its question is still up
    doomed = []

    def close_then_yes(*a, **k):
        for one in doomed:
            win.close_tab(win.tabs.indexOf(one), ask=False)
            B.sip.delete(one)
        return Yes

    answering, B.QMessageBox.question = B.QMessageBox.question, close_then_yes
    tab = win.new_tab(url="about:blank", session="main")
    doomed.append(tab)
    other = "https://127.0.0.2:%d/" % tls.server_address[1]
    tab.load(B.QUrl(other))
    H.wait_for(lambda: B.sip.isdeleted(tab), 6000)
    H.spin(500)
    check("a tab closed under its question takes nothing down with it",
          B.sip.isdeleted(tab))
    B.QMessageBox.question = answering
    answer[0] = No
    tls.shutdown()
B.QMessageBox.question = real_question

print("\n(2) a site that is always opened privately")
here = srv.url("/a")
host = B.QUrl(here).host()
view = title_after(here, want="here")
check("without the rule it is an ordinary tab",
      view.title() == "here" and not view.private)
win.toggle_site_rule("alwaysPrivate", host)
before = win.tabs.count()
view = win.new_tab(url=srv.url("/b"))
H.wait_for(lambda: any(v.title() == "there" for v in win.private_tabs()), 6000)
H.spin(300)
found = [v for v in win.private_tabs() if v.title() == "there"]
check("with it, the site comes up in a private tab", len(found) == 1,
      [v.title() for v in win.private_tabs()])
check("...and the empty ordinary tab it started in is gone",
      win.tabs.count() == before + 1, (before, win.tabs.count()))
check("...and nothing about it is in the history",
      not any("/b" in str(row) for row in win.history), "")
win.toggle_site_rule("alwaysPrivate", host)
view = title_after(srv.url("/b"), want="there")
check("taken off the list, it is an ordinary tab again",
      view.title() == "there" and not view.private)

print("\n(3) what changed since the last start")
H.wait_for(lambda: any(win._ui_str("guardGpc") in t for t in said), 5000)
check("it is said after a start", any(win._ui_str("guardGpc") in t
                                      for t in said), said)

srv.stop()
print("FAILED: " + json.dumps(fails) if fails else "all ok")
sys.stdout.flush()
os._exit(1 if fails else 0)

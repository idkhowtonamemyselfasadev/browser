"""Screenshots — the visible page, the whole page, one element, an area.

A sibling module like theme_web.py, loaded the same safe way: if this
file is missing or broken the browser still starts, it simply has no
capture entries. browser.py calls visible(), full_page(), element(),
area(), save(), to_clipboard(), pin(), clean() and redact(), and nothing
in here reaches back into the browser except through the view it is
handed.

Three things make a capture of a web page different from a capture of a
window. A page is taller than its window, so the whole page has to be
taken a screen at a time and stitched; the parts that are fixed to the
window (headers, cookie rails) would then appear once per screen, so
they are pinned down for the length of the capture; and a page often has
something on it that should not be in a picture at all — a password in a
field — so that can be blurred before the shutter.
"""

import os
import time

from PyQt6.QtCore import (QBuffer, QByteArray, QEventLoop, QIODevice, QRect,
                          Qt, QTimer)
from PyQt6.QtGui import (QColor, QGuiApplication, QImage, QPainter,
                         QPen, QPixmap)
from PyQt6.QtWidgets import QLabel, QWidget, QVBoxLayout

# the formats he can ask for, and what Qt calls them
FORMATS = {"png": "PNG", "jpeg": "JPEG", "jpg": "JPEG", "webp": "WEBP"}

# while a capture is running the page is held still: nothing fixed to
# the window, no scrollbars, no caret, and (optionally) no cookie rails
CLEAN_JS = """(function (on) {
  var s = document.getElementById("__shotclean");
  if (s) s.remove();
  // back as each one was: an inline position:fixed of the site's own
  // was taken away for good, and its header stopped being pinned
  (window.__shotPinned || []).forEach(function (one) {
    if (one.v) one.el.style.setProperty("position", one.v, one.p);
    else one.el.style.removeProperty("position");
  });
  window.__shotPinned = [];
  if (!on) return "off";
  s = document.createElement("style");
  s.id = "__shotclean";
  s.textContent =
    "::-webkit-scrollbar { display: none !important; }"
    + "html { scrollbar-width: none !important; }"
    + "*, *::before, *::after { animation-play-state: paused !important;"
    + " transition: none !important; caret-color: transparent !important; }";
  document.documentElement.appendChild(s);
  // what is fixed to the window would otherwise be in every screen of a
  // long capture; each one is put back where it belongs in the page
  var all = document.querySelectorAll("body *");
  for (var i = 0; i < all.length && i < 6000; i++) {
    var cs = getComputedStyle(all[i]);
    if (cs.position === "fixed" || cs.position === "sticky") {
      window.__shotPinned.push({
        el: all[i],
        v: all[i].style.getPropertyValue("position"),
        p: all[i].style.getPropertyPriority("position")});
      all[i].style.setProperty("position", "absolute", "important");
    }
  }
  return "on";
})(%s)"""

# anything that should not end up in a picture: what is typed in a
# password field, and anything he marked himself
REDACT_JS = """(function (on) {
  var s = document.getElementById("__shotredact");
  if (s) s.remove();
  if (!on) return "off";
  s = document.createElement("style");
  s.id = "__shotredact";
  s.textContent = "input[type=password], [data-redact],"
    + " .__redact { filter: blur(7px) !important; }";
  document.documentElement.appendChild(s);
  /* how many things it blurs: none, and a capture need not wait for
     the blurred frame to be painted */
  return document.querySelectorAll(
    "input[type=password], [data-redact], .__redact").length;
})(%s)"""

# how tall the page is, how wide, and where it is scrolled to
METRICS_JS = """(function () {
  var d = document.documentElement, b = document.body || d;
  return [Math.max(d.scrollHeight, b.scrollHeight),
          Math.max(d.scrollWidth, b.scrollWidth),
          window.innerHeight, window.innerWidth,
          window.scrollX, window.scrollY,
          window.devicePixelRatio || 1];
})()"""

ELEMENT_JS = """(function (sel) {
  var el = document.querySelector(sel);
  if (!el) return null;
  el.scrollIntoView({block: "center", inline: "center",
                     behavior: "instant"});
  var r = el.getBoundingClientRect();
  return [r.left, r.top, r.width, r.height, window.scrollX, window.scrollY];
})(%s)"""

RECT_JS = """(function (sel) {
  var el = document.querySelector(sel);
  if (!el) return null;
  var r = el.getBoundingClientRect();
  return [r.left, r.top, r.width, r.height];
})(%s)"""

POINT_JS = """(function (x, y) {
  var el = document.elementFromPoint(x, y);
  if (!el) return null;
  var r = el.getBoundingClientRect();
  return [r.left, r.top, r.width, r.height];
})(%s, %s)"""


def _spin(ms):
    """Let the engine paint. A capture is one of the few places that
    genuinely has to wait for a frame."""
    loop = QEventLoop()
    QTimer.singleShot(ms, loop.quit)
    loop.exec()


def _js(view, code, world):
    """runJavaScript is asynchronous; a capture needs the answer before
    it can take the next step, so this one waits for it."""
    box = {}
    loop = QEventLoop()

    def done(value):
        box["v"] = value
        loop.quit()
    view.page().runJavaScript(code, world, done)
    QTimer.singleShot(4000, loop.quit)
    loop.exec()
    return box.get("v")


def clean(view, world, on=True):
    """Hold the page still for a capture, and put it back afterwards."""
    return _js(view, CLEAN_JS % ("true" if on else "false"), world)


def redact(view, world, on=True):
    """Blur what should not be in a picture."""
    return _js(view, REDACT_JS % ("true" if on else "false"), world)


# the blur a capture holds (a recording, a stitched page) put back on a
# page that has lost it: the tab went on to another page and the new
# document has no style. Never taken off here -- the holder does that.
REDACT_KEEP_JS = """(function () {
  if (document.getElementById("__shotredact") || !document.documentElement)
    return 0;
  var s = document.createElement("style");
  s.id = "__shotredact";
  s.textContent = "input[type=password], [data-redact],"
    + " .__redact { filter: blur(7px) !important; }";
  document.documentElement.appendChild(s);
  return document.querySelectorAll(
    "input[type=password], [data-redact], .__redact").length;
})()"""


def keep_redacted(view, world):
    """The held blur back on a page that lost it: how many things it
    had to cover again (0 when it was still there)."""
    return _js(view, REDACT_KEEP_JS, world)


def visible(view):
    """What is on the screen now."""
    return view.grab().toImage()


def area(view, rect):
    """A rectangle of what is on the screen, in device pixels."""
    shot = visible(view)
    if shot.isNull():
        return shot
    box = QRect(int(rect[0]), int(rect[1]), int(rect[2]), int(rect[3]))
    box = box.intersected(QRect(0, 0, shot.width(), shot.height()))
    if box.isEmpty():
        return QImage()
    return shot.copy(box)


def full_page(view, world, settle=160, limit=30000):
    """The whole scrolling page, one screen at a time.

    The page is held still first (see CLEAN_JS), then walked down a
    screen at a time with a moment at each stop for lazy images to
    arrive, and the screens are painted into one tall image. The last
    screen is usually a part-screen, so it is taken from the bottom of
    the page and painted at the bottom of the image rather than
    stretched.

    limit is there because some pages are endless: a timeline that grows
    as you scroll would otherwise capture until the memory ran out."""
    try:
        metrics = _js(view, METRICS_JS, world)
        if not metrics:
            return visible(view)
        height, width, inner_h, inner_w, was_x, was_y, ratio = metrics
        shot = visible(view)
        if shot.isNull() or not inner_h:
            return shot
    except RuntimeError:
        return QImage()         # the tab went before the first screen
    scale = shot.height() / float(inner_h)      # device pixels per CSS pixel
    out = QImage()
    painter = None
    gone = False
    try:
        clean(view, world, True)
        # how tall the page is NOW: a sticky header becomes absolute in
        # clean() and leaves the flow, so the page is shorter by its
        # height; measured before, the picture was too tall (white at
        # the bottom) and every screen but the first sat shifted
        again = _js(view, METRICS_JS, world)
        if again:
            height = again[0]
        height = max(1, min(int(height), limit))
        out = QImage(shot.width(), max(1, int(height * scale)),
                     QImage.Format.Format_ARGB32)
        out.fill(Qt.GlobalColor.white)
        painter = QPainter(out)
        y = 0
        while y < height:
            _js(view, "window.scrollTo(0, %d)" % y, world)
            _spin(settle)
            screen = visible(view)
            if screen.isNull():
                break
            top = int(y * scale)
            if y + inner_h > height:
                # the last screen. Where the page really is matters: one
                # that ends here could not scroll to y, so what is wanted
                # is lower on the screen; one that goes on past the limit
                # did scroll to y, and what is wanted is at the TOP --
                # taking the bottom there pasted content from beyond the
                # limit into the last band of the picture.
                at = _js(view, "window.scrollY", world)
                try:
                    at = float(at)
                except (TypeError, ValueError):
                    at = float(max(0, height - inner_h))
                keep = int((height - y) * scale)
                start = max(0, min(screen.height() - keep,
                                   int((y - at) * scale)))
                painter.drawImage(0, out.height() - keep, screen,
                                  0, start, screen.width(), keep)
                break
            painter.drawImage(0, top, screen)
            y += inner_h
    except RuntimeError:
        # the tab was closed in the middle of the walk: its waits came
        # back to a deleted view. No picture, and no exception out of a
        # slot.
        gone = True
    finally:
        if painter is not None:
            painter.end()
        try:
            clean(view, world, False)
            _js(view, "window.scrollTo(%d, %d)" % (was_x, was_y), world)
        except RuntimeError:
            pass
    return QImage() if gone else out


def element(view, world, selector):
    """One element, named by a CSS selector, brought into view first."""
    box = _js(view, ELEMENT_JS % _q(selector), world)
    if not box:
        return QImage()
    _spin(160)
    # where it is NOW: a page with smooth scrolling was still moving when
    # the first reading was taken, and the crop landed beside the element
    again = _js(view, RECT_JS % _q(selector), world)
    if again:
        box = again
    shot = visible(view)
    if shot.isNull():
        return shot
    metrics = _js(view, METRICS_JS, world)
    scale = (shot.height() / float(metrics[2])
             if metrics and metrics[2] else 1.0)
    left, top, width, height = (box[0] * scale, box[1] * scale,
                                box[2] * scale, box[3] * scale)
    return area(view, (left, top, width, height))


def element_at(view, world, x, y):
    """The element under a point — what an element capture aims with."""
    return _js(view, POINT_JS % (int(x), int(y)), world)


def _q(text):
    return '"' + str(text).replace("\\", "\\\\").replace('"', '\\"') + '"'


def to_clipboard(image):
    if image is None or image.isNull():
        return False
    QGuiApplication.clipboard().setImage(image)
    return True


def encode(image, fmt="png", quality=-1):
    """The image as bytes, for saving or for measuring how big it is."""
    if image is None or image.isNull():
        return b""
    data = QByteArray()
    buf = QBuffer(data)
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    ok = image.save(buf, FORMATS.get(fmt.lower(), "PNG"), quality)
    buf.close()
    # a WebP over 16383 px (a JPEG over 65535) cannot be written: what
    # was left in the buffer is not a picture
    return bytes(data) if ok else b""


def fit_under(image, limit_bytes, fmt="jpeg"):
    """The same picture small enough to go somewhere with a size limit
    (Discord's, by default 10 MB). Quality first, then size: a readable
    screenshot at 70% quality beats a sharp one scaled to a postcard."""
    raw = encode(image, fmt, 92)
    if raw and len(raw) <= limit_bytes:
        return raw, image
    shrunk = image
    for quality in (80, 70, 60, 50):
        raw = encode(shrunk, fmt, quality)
        if raw and len(raw) <= limit_bytes:
            return raw, shrunk
    for _ in range(4):
        shrunk = shrunk.scaled(int(shrunk.width() * .75),
                              int(shrunk.height() * .75),
                              Qt.AspectRatioMode.KeepAspectRatio,
                              Qt.TransformationMode.SmoothTransformation)
        raw = encode(shrunk, fmt, 70)
        if raw and len(raw) <= limit_bytes:
            return raw, shrunk
    return raw, shrunk


def name_for(pattern, title="", host="", fmt="png"):
    """The file name, from his pattern. %Y %m %d %H %M %S are the
    clock's, {title} and {site} are the page's."""
    stamp = time.strftime(pattern or "shot-%Y%m%d-%H%M%S")
    safe = "".join(c for c in (title or "") if c.isalnum() or c in " -_")[:60]
    stamp = stamp.replace("{title}", safe.strip() or "page")
    stamp = stamp.replace("{site}", host or "page")
    # .jpg and .jpeg are one format: a pattern ending .jpg with JPEG
    # chosen came out as shot.jpg.jpeg
    ends = ((".jpg", ".jpeg") if fmt.lower() in ("jpg", "jpeg")
            else ("." + fmt.lower(),))
    if not stamp.lower().endswith(ends):
        stamp += "." + fmt.lower()
    return stamp


def _write_atomic(path, raw):
    """Write bytes so that the final name is either the whole file or
    not there: to a hidden name in the same folder first, then moved
    into place. A full disk used to leave a truncated picture under the
    real name, which the next save then skipped over. Raises OSError,
    with nothing left behind."""
    path = str(path)
    part = os.path.join(os.path.dirname(path), ".%s.%d-%d.part" % (
        os.path.basename(path), os.getpid(), time.time_ns()))
    try:
        with open(part, "xb") as handle:
            handle.write(raw)
        os.replace(part, path)
    except BaseException:
        try:
            os.remove(part)
        except OSError:
            pass
        raise


def save(image, directory, pattern="shot-%Y%m%d-%H%M%S", title="", host="",
         fmt="png", quality=-1, data=None):
    """Write it out; returns the path, or None if it could not be.
    `data` is the picture already encoded (fit_under's bytes), written
    as it is."""
    raw = data if data else encode(image, fmt, quality)
    if not raw and not data and str(fmt).lower() != "png":
        # the chosen format could not hold it (a very tall page as WebP):
        # a PNG, named as one, rather than losing the whole stitched shot
        fmt = "png"
        raw = encode(image, fmt, quality)
    if not raw:
        return None
    path = directory / name_for(pattern, title, host, fmt)
    # a pattern with a folder in it ("%Y-%m/shot") never saved: only the
    # top folder was made. One that climbs out of it ("../") is put
    # back inside it, under its own last part (376)
    try:
        inside = path.resolve().is_relative_to(directory.resolve())
    except (OSError, ValueError):
        inside = False
    if not inside:
        path = directory / path.name
    # the stem and the extension of the first name, taken once: re-read
    # from the renamed path each pass, shot.png and shot-2.png made
    # shot-2-3.png
    stem, ext = path.stem, path.suffix
    n = 2
    while path.exists():
        path = path.parent / ("%s-%d%s" % (stem, n, ext))
        n += 1
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        _write_atomic(path, raw)
    except OSError:
        return None
    return path


class PinnedShot(QWidget):
    """A capture kept in a small window above everything, to copy from
    or compare against while working in another tab."""

    def __init__(self, image, title="", parent=None):
        super().__init__(parent, Qt.WindowType.Tool
                         | Qt.WindowType.WindowStaysOnTopHint)
        self.setWindowTitle(title or "Screenshot")
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        label = QLabel(self)
        shown = image
        # 900 of the picture's own (device-independent) pixels: on a 2x
        # screen the picture is twice as wide in device pixels
        ratio = image.devicePixelRatio() or 1.0
        if image.width() > 900 * ratio:
            shown = image.scaledToWidth(
                int(900 * ratio), Qt.TransformationMode.SmoothTransformation)
        label.setPixmap(QPixmap.fromImage(shown))
        lay.addWidget(label)
        self.image = image
        # the label draws the pixmap at its device-independent size; the
        # window was sized from device pixels, twice the picture on hi-dpi
        size = shown.deviceIndependentSize()
        self.resize(max(1, int(round(size.width()))),
                    max(1, int(round(size.height()))))

    def mouseDoubleClickEvent(self, _event):
        to_clipboard(self.image)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        elif event.key() == Qt.Key.Key_C and (
                event.modifiers() & Qt.KeyboardModifier.ControlModifier):
            to_clipboard(self.image)
        else:
            super().keyPressEvent(event)

# =====================================================================
# Moving pictures, written here
# =====================================================================
# A tab is grabbed frame by frame -- there is no other way: the engine
# hands an embedder pixels, not a stream. The frames are kept as images
# and written out at the end, which is what makes the replay buffer and
# the trimming possible at all: the recording is a list, so keeping the
# last thirty seconds and cutting the first two are the same operation.
#
# What writes the file:
#   * a GIF is written here, in full, with its own LZW coder -- Qt
#     cannot write one and ffmpeg may not be installed;
#   * WebM and MP4 are handed to ffmpeg when it is installed, and the
#     entry says so when it is not.


class Recording:
    """A list of frames and when each was taken.

    Deliberately plain: the thing that makes a replay buffer, a trim and
    a GIF all possible is that a recording is a list of pictures with
    timestamps and nothing cleverer."""

    def __init__(self, fps=10, seconds=0):
        self.fps = max(1, min(30, int(fps)))
        self.seconds = max(0, int(seconds))      # 0 = keep everything
        self.frames = []                         # (when, QImage)
        self.started = time.time()
        self.stopped = None
        self.clicks = []                         # what to draw on top

    def add(self, image, when=None):
        if image is None or image.isNull():
            return False
        self.frames.append((float(when or time.time()), image))
        if self.seconds:
            cut = self.frames[-1][0] - self.seconds
            while len(self.frames) > 2 and self.frames[0][0] < cut:
                del self.frames[0]
        return True

    def length(self):
        if not self.frames:
            return 0.0
        return self.frames[-1][0] - self.frames[0][0]

    def trimmed(self, start=0.0, end=None):
        """A copy with the ends cut off, by seconds from the start."""
        if not self.frames:
            return []
        first = self.frames[0][0]
        last = self.frames[-1][0] - first
        end = last if end is None else float(end)
        return [(when, image) for when, image in self.frames
                if start <= (when - first) <= end]


# ---- GIF, written out in full ---------------------------------------
# One palette for the whole animation (the 6x6x6 web cube plus a grey
# ramp), nearest-colour mapping, and the LZW coder the format calls for.
# Not a quantiser: a screen recording of a web page is flat colour, and
# a shared cube keeps every frame's colours the same between frames,
# which is what stops a GIF of a page from shimmering.

def _gif_palette():
    rows = []
    for r in range(6):
        for g in range(6):
            for b in range(6):
                rows.append((r * 51, g * 51, b * 51))
    for i in range(40):
        grey = int(i * 255 / 39)
        rows.append((grey, grey, grey))
    return rows


_GIF_PALETTE = _gif_palette()


def _gif_index(r, g, b, _cache={}):
    key = (r >> 3, g >> 3, b >> 3)
    found = _cache.get(key)
    if found is not None:
        return found
    best, score = 0, None
    for at, (pr, pg, pb) in enumerate(_GIF_PALETTE):
        cost = (pr - r) ** 2 + (pg - g) ** 2 + (pb - b) ** 2
        if score is None or cost < score:
            best, score = at, cost
    _cache[key] = best
    return best


def _lzw(indices, bits=8):
    """The GIF variant of LZW: a code table that grows, cleared when it
    reaches twelve bits, and codes packed low bit first into blocks of
    at most 255 bytes."""
    clear, end = 1 << bits, (1 << bits) + 1
    out = bytearray()
    bit_buffer = 0
    bit_count = 0
    width = bits + 1
    table = {}
    next_code = end + 1

    def push(code):
        nonlocal bit_buffer, bit_count
        bit_buffer |= code << bit_count
        bit_count += width
        while bit_count >= 8:
            out.append(bit_buffer & 0xFF)
            bit_buffer >>= 8
            bit_count -= 8

    push(clear)
    if not indices:
        push(end)
    else:
        current = bytes([indices[0]])
        for value in indices[1:]:
            nxt = current + bytes([value])
            if nxt in table:
                current = nxt
                continue
            push(table.get(current, current[0]) if len(current) > 1
                 else current[0])
            table[nxt] = next_code
            next_code += 1
            if next_code == (1 << width) + 1 and width < 12:
                width += 1
            elif next_code > 4095:
                push(clear)
                table = {}
                next_code = end + 1
                width = bits + 1
            current = bytes([value])
        push(table.get(current, current[0]) if len(current) > 1
             else current[0])
        push(end)
    if bit_count:
        out.append(bit_buffer & 0xFF)
    # ...and into sub-blocks
    blocks = bytearray()
    at = 0
    while at < len(out):
        chunk = out[at:at + 255]
        blocks.append(len(chunk))
        blocks += chunk
        at += len(chunk)
    blocks.append(0)
    return bytes(blocks)


def frame_delays(times, fps=10):
    """How long each frame stays on screen, in milliseconds, from when
    each was taken: the gap to the next one (the last gets the average
    gap). Grabs run slower than the timer when the page is heavy, and
    one delay of 1000/fps for every frame played that recording too
    fast. One gap is capped at ten seconds, so a laptop that slept in
    the middle is not a ten-minute frame."""
    n = len(times)
    base = 1000.0 / max(1, fps)
    gaps = [min(10000.0, max(0.0, (times[i + 1] - times[i]) * 1000.0))
            for i in range(n - 1)]
    last = sum(gaps) / len(gaps) if gaps else base
    return gaps + [last] if n else []


def real_rate(times, fps=10):
    """The frame rate the recording really ran at, (frames - 1) over
    the time they span, when that is not the timer's: ffmpeg is told a
    constant rate, and the timer's was too fast for slow grabs."""
    if not times or len(times) < 2:
        return float(fps)
    # the same capped gaps as frame_delays: a laptop that slept in the
    # middle made the video's rate crawl while the GIF's did not
    span = sum(min(10.0, max(0.0, times[i + 1] - times[i]))
               for i in range(len(times) - 1))
    if span <= 0:
        return float(fps)
    real = (len(times) - 1) / span
    if abs(real - fps) <= 0.02 * fps:
        return float(fps)
    return max(1.0, min(60.0, real))


def write_gif(path, frames, delay_ms=100, width=0, height=0,
              delays_ms=None):
    """An animated GIF of these frames, written with nothing
    installed.

    `frames` is a list of QImage. They are scaled to the first one's
    size (or the size asked for), mapped onto one shared palette and
    LZW-coded. `delays_ms` is how long each stays (frame_delays), one
    per frame; without it every frame stays `delay_ms`. Returns the
    path, or "" when there was nothing to write."""
    pairs = [(one, delays_ms[at] if delays_ms is not None
              and at < len(delays_ms) else delay_ms)
             for at, one in enumerate(frames)
             if one is not None and not one.isNull()]
    rows = [one for one, _ms in pairs]
    if not rows:
        return ""
    width = int(width or rows[0].width())
    height = int(height or rows[0].height())
    if width < 1 or height < 1:
        return ""
    out = bytearray(b"GIF89a")
    out += bytes([width & 0xFF, width >> 8, height & 0xFF, height >> 8])
    out += bytes([0xF7, 0, 0])          # global table, 256 colours
    for r, g, b in _GIF_PALETTE:
        out += bytes([r, g, b])
    out += bytes([0, 0, 0]) * (256 - len(_GIF_PALETTE))
    # loop for ever (the Netscape extension, which is how a GIF loops)
    out += b"\x21\xFF\x0BNETSCAPE2.0\x03\x01\x00\x00\x00"
    owed = 0.0          # what rounding to hundredths took, paid back
    for one, ms in pairs:
        # GIF counts in hundredths, and a browser plays under 2 as 10
        want = float(ms) / 10.0 + owed
        delay = max(2, min(65535, int(round(want))))
        owed = max(-10.0, min(10.0, want - delay))
        shot = one
        if shot.width() != width or shot.height() != height:
            shot = shot.scaled(width, height,
                               Qt.AspectRatioMode.IgnoreAspectRatio,
                               Qt.TransformationMode.SmoothTransformation)
        shot = shot.convertToFormat(QImage.Format.Format_RGB888)
        indices = bytearray()
        for y in range(height):
            line = shot.constScanLine(y)
            raw = bytes(line.asarray(width * 3)) if hasattr(line, "asarray") \
                else bytes(shot.copy(0, y, width, 1).constBits().asstring(
                    width * 3))
            for x in range(width):
                indices.append(_gif_index(raw[x * 3], raw[x * 3 + 1],
                                          raw[x * 3 + 2]))
        out += b"\x21\xF9\x04\x00"
        out += bytes([delay & 0xFF, delay >> 8, 0, 0])
        out += b"\x2C"
        out += bytes([0, 0, 0, 0, width & 0xFF, width >> 8,
                      height & 0xFF, height >> 8, 0])
        out += bytes([8])
        out += _lzw(bytes(indices), 8)
    out += b"\x3B"
    try:
        _write_atomic(path, bytes(out))
    except OSError:
        return ""
    return str(path)


def frames_to_video(frames, path, fps=10, ffmpeg="ffmpeg", quality="good",
                    times=None):
    """These frames as a WebM or MP4, through ffmpeg.

    Each frame is handed over as a PNG on ffmpeg's standard input, so
    nothing is written to disk twice and no temporary folder is left
    behind. Returns the path, or "" when ffmpeg is not there or said
    no. `times` (when each frame was taken, one per frame) gives the
    rate the recording really ran at."""
    import subprocess
    keep = [at for at, one in enumerate(frames)
            if one is not None and not one.isNull()]
    rows = [frames[at] for at in keep]
    if not rows or not ffmpeg:
        return ""
    if times is not None and len(times) == len(frames):
        fps = real_rate([times[at] for at in keep], fps)
    want = str(path).lower()
    if want.endswith(".mp4"):
        codec = ["-c:v", "libx264", "-pix_fmt", "yuv420p"]
    else:
        codec = ["-c:v", "libvpx-vp9", "-pix_fmt", "yuv420p"]
    # yuv420p needs an even width and height; a 1279 px wide grab was
    # refused and the whole recording lost
    codec = ["-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2"] + codec
    rate = {"best": ["-crf", "20"], "good": ["-crf", "32"],
            "small": ["-crf", "42"]}.get(quality, ["-crf", "32"])
    args = [ffmpeg, "-y", "-f", "image2pipe", "-framerate", "%g" % round(float(fps), 3),
            "-i", "-"] + codec + rate + ["-b:v", "0", str(path)]
    try:
        proc = subprocess.Popen(args, stdin=subprocess.PIPE,
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL)
    except OSError:
        return ""
    try:
        for one in rows:
            proc.stdin.write(encode(one, "png"))
        proc.stdin.close()
        proc.wait(timeout=120)
    except (OSError, BrokenPipeError, subprocess.TimeoutExpired):
        try:
            proc.kill()
            proc.wait(timeout=5)
        except (OSError, subprocess.TimeoutExpired):
            pass
        _drop_partial(path)
        return ""
    if proc.returncode != 0:
        _drop_partial(path)
        return ""
    return str(path)


def _drop_partial(path):
    """A failed or killed ffmpeg leaves a part-written file behind."""
    try:
        os.remove(str(path))
    except OSError:
        pass


# =====================================================================
# The editor after the shutter
# =====================================================================
# Crop, arrows, boxes, numbered markers, text and blur -- drawn onto the
# image itself with QPainter, so what is saved is exactly what is shown
# and there is no scene graph to serialise. Every step is a method that
# takes coordinates, which is what makes it testable without a mouse.


class Annotator:
    """A picture being marked up."""

    def __init__(self, image, colour="#f38ba8"):
        self.base = QImage(image)
        self.image = QImage(image)
        self.colour = colour
        self.steps = []
        self.counter = 0

    def _paint(self):
        painter = QPainter(self.image)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        return painter

    def crop(self, x, y, width, height):
        box = QRect(int(x), int(y), int(width), int(height)).intersected(
            QRect(0, 0, self.image.width(), self.image.height()))
        if box.isEmpty():
            return False
        # base stays the picture as it came: undo replays every step,
        # the crop included, from it. Moving it here made the replay cut
        # the crop out of an already cropped picture.
        self.image = self.image.copy(box)
        self.steps.append(("crop", box.x(), box.y(), box.width(),
                           box.height()))
        return True

    def box(self, x, y, width, height, thick=3):
        painter = self._paint()
        pen = QPen(QColor(self.colour))
        pen.setWidth(int(thick))
        painter.setPen(pen)
        painter.drawRect(int(x), int(y), int(width), int(height))
        painter.end()
        self.steps.append(("box", x, y, width, height))
        return True

    def arrow(self, x1, y1, x2, y2, thick=3):
        painter = self._paint()
        pen = QPen(QColor(self.colour))
        pen.setWidth(int(thick))
        painter.setPen(pen)
        painter.drawLine(int(x1), int(y1), int(x2), int(y2))
        # the head, as two lines back from the point
        import math
        angle = math.atan2(y2 - y1, x2 - x1)
        for side in (-0.4, 0.4):
            painter.drawLine(
                int(x2), int(y2),
                int(x2 - 16 * math.cos(angle + side)),
                int(y2 - 16 * math.sin(angle + side)))
        painter.end()
        self.steps.append(("arrow", x1, y1, x2, y2))
        return True

    def marker(self, x, y, radius=14):
        """A numbered circle: one, two, three, as a tutorial wants."""
        self.counter += 1
        painter = self._paint()
        painter.setBrush(QColor(self.colour))
        pen = QPen(QColor("#11111b"))
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawEllipse(int(x - radius), int(y - radius),
                            radius * 2, radius * 2)
        painter.setPen(QPen(QColor("#11111b")))
        font = painter.font()
        font.setBold(True)
        font.setPixelSize(int(radius * 1.3))
        painter.setFont(font)
        painter.drawText(QRect(int(x - radius), int(y - radius),
                               radius * 2, radius * 2),
                         Qt.AlignmentFlag.AlignCenter, str(self.counter))
        painter.end()
        self.steps.append(("marker", x, y, self.counter))
        return self.counter

    def text(self, x, y, words, size=18):
        painter = self._paint()
        font = painter.font()
        font.setPixelSize(int(size))
        font.setBold(True)
        painter.setFont(font)
        painter.setPen(QPen(QColor(self.colour)))
        painter.drawText(int(x), int(y), str(words))
        painter.end()
        self.steps.append(("text", x, y, str(words)))
        return True

    def blur(self, x, y, width, height, radius=8):
        """A rectangle made unreadable, by scaling it down and back up.

        A box average would be a filter nobody can read through either;
        this is three lines and exactly as irreversible."""
        box = QRect(int(x), int(y), int(width), int(height)).intersected(
            QRect(0, 0, self.image.width(), self.image.height()))
        if box.isEmpty():
            return False
        patch = self.image.copy(box)
        small = patch.scaled(max(1, box.width() // max(2, radius)),
                             max(1, box.height() // max(2, radius)),
                             Qt.AspectRatioMode.IgnoreAspectRatio,
                             Qt.TransformationMode.SmoothTransformation)
        back = small.scaled(box.width(), box.height(),
                            Qt.AspectRatioMode.IgnoreAspectRatio,
                            Qt.TransformationMode.FastTransformation)
        painter = self._paint()
        painter.drawImage(box.topLeft(), back)
        painter.end()
        self.steps.append(("blur", box.x(), box.y(), box.width(),
                           box.height()))
        return True

    def stamp(self, words, where="bottom"):
        """A strip along the edge with the address and the date on it --
        which is what makes a capture a record rather than a picture."""
        height = 26
        tall = self.image.height() + height
        sheet = QImage(self.image.width(), tall, QImage.Format.Format_RGB32)
        sheet.fill(QColor("#11111b"))
        painter = QPainter(sheet)
        top = height if where == "top" else 0
        painter.drawImage(0, top, self.image)
        font = painter.font()
        font.setPixelSize(14)
        painter.setFont(font)
        painter.setPen(QPen(QColor("#cdd6f4")))
        painter.drawText(QRect(8, 0 if where == "top" else self.image.height(),
                               self.image.width() - 16, height),
                         Qt.AlignmentFlag.AlignVCenter, str(words))
        painter.end()
        self.image = sheet
        self.steps.append(("stamp", str(words), where))
        return True

    def undo(self):
        """Everything again except the last step -- which is why the
        steps are kept as data rather than painted and forgotten."""
        if not self.steps:
            return False
        self.steps.pop()
        steps, self.steps = list(self.steps), []
        self.image = QImage(self.base)
        self.counter = 0
        for step in steps:
            name = step[0]
            if name == "crop":
                self.crop(*step[1:])
            elif name == "box":
                self.box(*step[1:])
            elif name == "arrow":
                self.arrow(*step[1:])
            elif name == "marker":
                self.marker(step[1], step[2])
            elif name == "text":
                self.text(*step[1:])
            elif name == "blur":
                self.blur(*step[1:])
            elif name == "stamp":
                self.stamp(*step[1:])
        return True


def diff_images(first, second, colour="#f38ba8", tolerance=24):
    """What changed between two captures, drawn on the second one.

    Pixel by pixel with a tolerance, because a page re-rendered is
    never identical: anti-aliasing moves by a value or two and a diff
    that shouts about that is a diff nobody reads. Returns the picture
    and how many pixels really moved."""
    if first is None or second is None or first.isNull() or second.isNull():
        return QImage(), 0
    width = min(first.width(), second.width())
    height = min(first.height(), second.height())
    if width < 1 or height < 1:
        return QImage(), 0
    left = first.convertToFormat(QImage.Format.Format_RGB32)
    right = second.convertToFormat(QImage.Format.Format_RGB32)
    # the bytes, not two pixelColor calls a pixel: on a 1080p view that
    # held the window for tens of seconds. Rows (and 16-pixel runs) that
    # are byte-identical are skipped whole, which on a page is nearly all
    # of them.
    lstep, rstep = left.bytesPerLine(), right.bytesPerLine()
    lbits = left.constBits()
    lbits.setsize(left.sizeInBytes())
    rbits = right.constBits()
    rbits.setsize(right.sizeInBytes())
    lraw, rraw = bytes(lbits), bytes(rbits)
    out = bytearray(rraw)
    mark = QColor(colour)
    paint = bytes((mark.blue(), mark.green(), mark.red(), 255))
    span = width * 4
    changed = 0
    for y in range(height):
        a = lraw[y * lstep:y * lstep + span]
        b = rraw[y * rstep:y * rstep + span]
        if a == b:
            continue
        for run in range(0, span, 64):
            if a[run:run + 64] == b[run:run + 64]:
                continue
            for x in range(run, min(run + 64, span), 4):
                if (abs(a[x] - b[x]) + abs(a[x + 1] - b[x + 1])
                        + abs(a[x + 2] - b[x + 2])) <= tolerance:
                    continue
                changed += 1
                at = y * rstep + x
                out[at:at + 4] = paint
    picture = QImage(bytes(out), right.width(), right.height(), rstep,
                     QImage.Format.Format_RGB32).copy()
    return picture, changed

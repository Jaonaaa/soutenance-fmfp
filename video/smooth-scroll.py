"""Smooth the jerky scrolls of the demo video without bending the page.

The CDP screencast only delivers a frame when the page changes, so a scroll
arrives as a few big jumps. `smooth-motion.py` (V4) filled those gaps with a
per-pixel optical flow, which bends text whenever content also appears or
reflows. This script only treats true scrolls, and moves the page as one rigid
block:

  - for each move A -> B, it measures the fixed header and sidebar (identical in
    A and B) and the vertical offset d of the scrolling area;
  - an in-between frame at progress a shows the document offset by a*d: each row
    is taken from A (first half) or B (second half) at the same document
    position, the other image filling what the first one does not cover;
  - changes that are not a scroll (content appearing in place, panels, chat
    answers) are copied unchanged, as clean instant switches.

usage: python3 video/smooth-scroll.py <in.mp4> <out.mp4>
Run with: uv run --no-project --isolated --with opencv-python-headless --with numpy python ...
"""
import subprocess
import sys

import cv2
import numpy as np

SRC, OUT = sys.argv[1], sys.argv[2]
CHANGE_THRESHOLD = 0.6     # mean abs grey diff (0-255, 400x225) that counts as "page changed"
MAX_MOVE_FRAMES = 75       # moves longer than 2.5 s are left alone
GAP_TOLERANCE = 3          # still frames allowed inside one move
MIN_SCROLL_PX = 16         # smaller vertical offsets (full resolution) are not scrolls
MAX_SCROLL_RESIDUAL = 12.0  # grey error after the shift (0-255); above = too much new content
MIN_TOP = 40               # rows above this belong to the fixed top bar
MIN_FRAMES = 8             # spread very short scrolls over at least this many frames

cv2.setNumThreads(4)


def ease(t):
    return t * t * (3 - 2 * t)  # smoothstep


def grey_small(frame):
    return cv2.cvtColor(cv2.resize(frame, (400, 225), interpolation=cv2.INTER_AREA),
                        cv2.COLOR_BGR2GRAY).astype(np.float32)


cap = cv2.VideoCapture(SRC)
fps = cap.get(cv2.CAP_PROP_FPS)
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
changed = np.zeros(total, dtype=bool)
prev = None
for i in range(total):
    ok, f = cap.read()
    if not ok:
        total = i
        break
    g = grey_small(f)
    if prev is not None:
        changed[i] = np.abs(g - prev).mean() > CHANGE_THRESHOLD
    prev = g
cap.release()

moves = []
i = 1
while i < total:
    if changed[i]:
        q = i
        j = i + 1
        while j < total and (j - q) <= GAP_TOLERANCE + 1:
            if changed[j]:
                q = j
            j += 1
        A, B = i - 1, q
        if 1 <= B - A <= MAX_MOVE_FRAMES:
            moves.append((A, B))
        i = q + 1
    else:
        i += 1

cap = cv2.VideoCapture(SRC)


def read_at(idx):
    cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
    ok, f = cap.read()
    if not ok:
        raise RuntimeError(f"cannot read frame {idx}")
    return f


def scroll_geometry(fa, fb):
    """Return (top, left, d, residual) of the scrolling area, or None."""
    ga = cv2.cvtColor(fa, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gb = cv2.cvtColor(fb, cv2.COLOR_BGR2GRAY).astype(np.float32)
    diff = np.abs(ga - gb)
    cols = diff.mean(axis=0)
    rows = diff[:, W // 4:].mean(axis=1)
    moving_cols = np.where(cols > 1.5)[0]
    moving_rows = np.where(rows > 1.5)[0]
    if len(moving_cols) == 0 or len(moving_rows) == 0:
        return None
    left, top = int(moving_cols[0]), int(moving_rows[0])
    # The top bar (~48 px) never scrolls: a change that reaches it is not a scroll.
    if top < MIN_TOP or H - top < 200 or W - left < 400:
        return None
    ca, cb = ga[top:, left:], gb[top:, left:]
    win = cv2.createHanningWindow(ca.shape[::-1], cv2.CV_32F)
    (dx, dy), _ = cv2.phaseCorrelate(ca, cb, win)
    d = int(round(dy))
    if abs(dx) > 2 or abs(d) < MIN_SCROLL_PX or abs(d) > (H - top) * 0.8:
        return None
    if d < 0:   # content moved up: A[y] == B[y + d]
        res = float(np.abs(ca[-d:, 8:-8] - cb[:d, 8:-8]).mean())
    else:
        res = float(np.abs(ca[:-d, 8:-8] - cb[d:, 8:-8]).mean())
    if res > MAX_SCROLL_RESIDUAL:
        return None
    return top, left, d, res


def frame_at(fa, fb, top, left, d, a):
    """Document offset a*d inside the scrolling area; header and sidebar from A or B."""
    base = (fa if a < 0.5 else fb).copy()
    off = a * d                              # content of A at y is shown at y + off
    region_h = H - top
    ys = np.arange(region_h, dtype=np.float32)
    src_a = ys - off                         # row of A to show at each output row
    src_b = ys - off + d                     # same document position in B
    ok_a = (src_a >= 0) & (src_a <= region_h - 1)
    ok_b = (src_b >= 0) & (src_b <= region_h - 1)
    first, second = (src_a, src_b) if a < 0.5 else (src_b, src_a)
    ok_first, ok_second = (ok_a, ok_b) if a < 0.5 else (ok_b, ok_a)
    use_first = ok_first | ~ok_second
    src = np.where(use_first, first, second).clip(0, region_h - 1)
    img_first = (fa if a < 0.5 else fb)[top:, left:]
    img_second = (fb if a < 0.5 else fa)[top:, left:]
    map_x = np.tile(np.arange(W - left, dtype=np.float32), (region_h, 1))
    map_y = np.repeat(src[:, None], W - left, axis=1).astype(np.float32)
    out_first = cv2.remap(img_first, map_x, map_y, cv2.INTER_LINEAR)
    out_second = cv2.remap(img_second, map_x, map_y, cv2.INTER_LINEAR)
    mask = np.repeat(use_first[:, None], W - left, axis=1)[..., None]
    base[top:, left:] = np.where(mask, out_first, out_second)
    return base


plans = {}
smoothed = 0
for A, B in moves:
    fa, fb = read_at(A), read_at(B)
    geo = scroll_geometry(fa, fb)
    if geo is None:
        print(f"move {A}->{B} ({A / fps:.2f}s) kept as is", file=sys.stderr)
        continue
    top, left, d, res = geo
    # Spread a very short scroll over a few more frames, borrowing still frames after B.
    end = max(B, A + MIN_FRAMES)
    if end > B:
        tail = [read_at(k) for k in range(B + 1, end + 1)]
        if any(np.abs(grey_small(t) - grey_small(fb)).mean() > CHANGE_THRESHOLD for t in tail):
            end = B
    n = end - A
    for k in range(A + 1, end):
        plans[k] = (A, B, top, left, d, ease((k - A) / n))
    smoothed += 1
    print(f"move {A}->{B} ({A / fps:.2f}s) scroll d={d:+d}px top={top} left={left} "
          f"res={res:.1f} -> smoothed over {n} frames", file=sys.stderr)

print(f"frames={total} moves={len(moves)} scrolls_smoothed={smoothed}", file=sys.stderr)

ff = subprocess.Popen(
    ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
     "-s", f"{W}x{H}", "-r", f"{fps:.6f}", "-i", "-", "-an",
     "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-movflags", "+faststart", OUT],
    stdin=subprocess.PIPE)
cache = {}
seq = cv2.VideoCapture(SRC)
for idx in range(total):
    ok, f = seq.read()
    if not ok:
        break
    if idx in plans:
        A, B, top, left, d, a = plans[idx]
        if (A, B) not in cache:
            cache.clear()
            cache[(A, B)] = (read_at(A), read_at(B))
        fa, fb = cache[(A, B)]
        f = frame_at(fa, fb, top, left, d, a)
    ff.stdin.write(np.ascontiguousarray(f).tobytes())
ff.stdin.close()
ff.wait()
print("wrote", OUT, file=sys.stderr)

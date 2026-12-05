"""Smooth jerky scrolls in the demo video by motion-compensated interpolation.

The CDP screencast only delivers a frame when the page changes, so a scroll
arrives as a few large jumps separated by still frames. This script finds each
run of changing frames (a "move"), and re-renders the frames between the last
still frame before the move (A) and the first still frame after it (B) with
optical-flow warping, eased over the real duration of the move. Frames that
are not inside a move, and hard cuts, are copied unchanged.

usage: python3 video/smooth-motion.py <in.mp4> <out.mp4>
"""
import subprocess
import sys

import cv2
import numpy as np

SRC, OUT = sys.argv[1], sys.argv[2]
CHANGE_THRESHOLD = 0.6     # mean abs grey diff (0-255) that counts as "page changed"
MAX_MOVE_FRAMES = 75       # moves longer than 2.5 s are left alone
MAX_CUT_DIFF = 45.0        # A/B this different = scene cut, leave alone
GAP_TOLERANCE = 3          # still frames allowed inside one move
MAX_RESIDUAL = 14.0        # mean abs error after warping A onto B; above = flow failed
MAX_SCROLL_RESIDUAL = 6.0  # mean abs error after a pure vertical shift (800x450); above = not a scroll
CONTENT_X0, CONTENT_Y0 = 150, 110  # content area at 800x450: below the fixed top bar, step bar and tabs
DRY_RUN = bool(int(__import__("os").environ.get("DRY_RUN", "0")))

cv2.setNumThreads(4)


def ease(t):
    return t * t * (3 - 2 * t)  # smoothstep


def grey_small(frame):
    return cv2.cvtColor(cv2.resize(frame, (400, 225), interpolation=cv2.INTER_AREA),
                        cv2.COLOR_BGR2GRAY).astype(np.float32)


# ---- pass 1: find which frames changed -------------------------------------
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

# ---- group changed frames into moves ---------------------------------------
moves = []
i = 1
while i < total:
    if changed[i]:
        p = i
        q = i
        j = i + 1
        while j < total and (j - q) <= GAP_TOLERANCE + 1:
            if changed[j]:
                q = j
            j += 1
        A, B = p - 1, q
        if 2 <= B - A <= MAX_MOVE_FRAMES:
            moves.append((A, B))
        i = q + 1
    else:
        i += 1

# ---- decide which moves are smooth-able (not cuts) -------------------------
cap = cv2.VideoCapture(SRC)


def read_at(idx):
    cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
    ok, f = cap.read()
    if not ok:
        raise RuntimeError(f"cannot read frame {idx}")
    return f


plans = {}  # frame index -> (A_frame, B_frame, alpha) for generated frames
kept_moves = []
for A, B in moves:
    fa, fb = read_at(A), read_at(B)
    ga, gb = grey_small(fa), grey_small(fb)
    if np.abs(ga - gb).mean() > MAX_CUT_DIFF:
        continue
    kept_moves.append((A, B))
    ga8 = cv2.cvtColor(cv2.resize(fa, (800, 450), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    gb8 = cv2.cvtColor(cv2.resize(fb, (800, 450), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    F = cv2.calcOpticalFlowFarneback(ga8, gb8, None, 0.5, 4, 25, 5, 7, 1.5, 0)
    Fb = cv2.calcOpticalFlowFarneback(gb8, ga8, None, 0.5, 4, 25, 5, 7, 1.5, 0)
    F = cv2.resize(F, (W, H)) * 2.0
    Fb = cv2.resize(Fb, (W, H)) * 2.0
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
    # Reject moves the flow cannot explain (reflowing text, new bubbles): blending
    # those would show ghost copies instead of a scroll.
    warped_end = cv2.remap(fa, (gx - F[..., 0]).astype(np.float32),
                           (gy - F[..., 1]).astype(np.float32), cv2.INTER_LINEAR,
                           borderMode=cv2.BORDER_REPLICATE)
    residual = np.abs(warped_end.astype(np.float32) - fb.astype(np.float32)).mean()
    print(f"move {A}->{B} residual={residual:.2f}", file=sys.stderr, end="")
    if residual > MAX_RESIDUAL:
        print("  -> kept as is (flow failed)", file=sys.stderr)
        kept_moves.pop()
        continue
    # Only a true scroll may be interpolated: the content area must move as one
    # block. Content that appears, grows or reflows (chat answers, panels, toasts)
    # would be bent by the per-pixel flow; those changes stay as clean cuts.
    ca8 = ga8[CONTENT_Y0:, CONTENT_X0:].astype(np.float32)
    cb8 = gb8[CONTENT_Y0:, CONTENT_X0:].astype(np.float32)
    (tdx, tdy), _ = cv2.phaseCorrelate(ca8, cb8, cv2.createHanningWindow(ca8.shape[::-1], cv2.CV_32F))
    shifted = cv2.warpAffine(ca8, np.float32([[1, 0, tdx], [0, 1, tdy]]), ca8.shape[::-1],
                             borderMode=cv2.BORDER_REPLICATE)
    m = int(abs(tdy)) + 8
    trans_res = float(np.abs(shifted - cb8)[m:-m, 8:-8].mean()) if ca8.shape[0] > 2 * m else 99.0
    is_scroll = abs(tdx) <= 1.5 and abs(tdy) >= 1.0 and trans_res <= MAX_SCROLL_RESIDUAL
    print(f" scroll dy={tdy:+.1f} trans_res={trans_res:.2f}"
          f"  -> {'smoothed' if is_scroll else 'kept as is (not a pure scroll)'}", file=sys.stderr)
    if not is_scroll:
        kept_moves.pop()
        continue
    if DRY_RUN:
        continue
    n = B - A
    for k in range(A + 1, B):
        alpha = ease((k - A) / n)
        # sample A at x - alpha*F(x), B at x - (1-alpha)*Fb(x)
        mapAx = (gx - alpha * F[..., 0]).astype(np.float32)
        mapAy = (gy - alpha * F[..., 1]).astype(np.float32)
        mapBx = (gx - (1 - alpha) * Fb[..., 0]).astype(np.float32)
        mapBy = (gy - (1 - alpha) * Fb[..., 1]).astype(np.float32)
        wa = cv2.remap(fa, mapAx, mapAy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        wb = cv2.remap(fb, mapBx, mapBy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        # One-sided warp (no cross-fade) so the moving content never shows two copies.
        plans[k] = wa if alpha < 0.5 else wb
cap.release()

if DRY_RUN:
    print(f"DRY RUN: moves_found={len(moves)} smoothed={len(kept_moves)}", file=sys.stderr)
    sys.exit(0)
print(f"frames={total} moves_found={len(moves)} moves_smoothed={len(kept_moves)} "
      f"generated={len(plans)}", file=sys.stderr)

# ---- pass 2: write output -------------------------------------------------
cap = cv2.VideoCapture(SRC)
ff = subprocess.Popen(
    ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
     "-s", f"{W}x{H}", "-r", f"{fps:.6f}", "-i", "-", "-an",
     "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-movflags", "+faststart", OUT],
    stdin=subprocess.PIPE)
for idx in range(total):
    ok, f = cap.read()
    if not ok:
        break
    out = plans.get(idx, f)
    ff.stdin.write(np.ascontiguousarray(out).tobytes())
ff.stdin.close()
ff.wait()
cap.release()
print("wrote", OUT, file=sys.stderr)

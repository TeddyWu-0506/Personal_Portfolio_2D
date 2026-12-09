#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render assets/img/og-home.png - the social card for / and /profile/.

The shipped card was generated on a machine without a CJK font, so every Chinese
glyph came out as a tofu box while the Latin line rendered fine. That is the worst
failure mode for an OG image: it looks like a broken file rather than a bug worth
reporting, so nobody reports it, and every share of the site advertises □□□□.

This rebuilds the same layout with real glyphs. Run:

    python3 tools/og_card.py

Fonts are resolved from the site's own stack (--f-cjk falls back to Hiragino Sans
GB after PingFang), so the card tracks the site rather than whatever happens to be
installed. Override with OG_CJK_FONT / OG_LATIN_FONT if a build box differs.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets/img/og-home.png')
W, H = 1200, 630

# Tokens, copied from assets/css/tokens.css so a palette change is a one-line edit.
BG = '#F2F0EA'        # --paper-1
INK = '#141512'       # --ink-900
INK_SOFT = '#55574F'  # --ink-600
LINE = '#D9D5CB'      # --line-1
WARM = '#6B5D4C'      # --warm-500
SIGNAL = '#9DE93C'    # --signal-500

CJK_CANDIDATES = [
    os.environ.get('OG_CJK_FONT', ''),
    '/System/Library/Fonts/PingFang.ttc',
    '/System/Library/Fonts/Hiragino Sans GB.ttc',
    '/System/Library/Fonts/STHeiti Medium.ttc',
]
LATIN_CANDIDATES = [
    os.environ.get('OG_LATIN_FONT', ''),
    '/System/Library/Fonts/HelveticaNeue.ttc',
    '/System/Library/Fonts/Helvetica.ttc',
]


def load(cands, size, bold=False):
    for p in cands:
        if not p or not os.path.exists(p):
            continue
        # .ttc is a collection: W6 / Bold lives at a non-zero face index.
        for idx in ((2, 0) if bold else (0, 1)):
            try:
                return ImageFont.truetype(p, size, index=idx)
            except Exception:
                continue
    raise SystemExit('no usable font among: %s' % [c for c in cands if c])


def main():
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)

    cjk = load(CJK_CANDIDATES, 66, bold=True)
    cjk_s = load(CJK_CANDIDATES, 25)
    latin = load(LATIN_CANDIDATES, 19)
    latin_s = load(LATIN_CANDIDATES, 25)

    x = 72
    d.text((x, 96), 'TEDDY WU · AI PRODUCT MANAGER', font=latin, fill=INK_SOFT, anchor='lm')
    d.line([(x, 142), (W - x, 142)], fill=LINE, width=2)

    d.text((x, 234), '把重复的工作，', font=cjk, fill=INK, anchor='lm')
    d.text((x, 328), '做成能运行的系统。', font=cjk, fill=INK, anchor='lm')

    # The sub-line mixes scripts on purpose: CJK set in the CJK face, the URL in the
    # Latin one so it does not pick up the wider CJK metrics. Both must fit the live
    # area - a share card that runs off the right edge reads as a broken image.
    tail = 'AI 产品经理 · 两套可运行的 AI 系统 · '
    tx = x + d.textlength(tail, font=cjk_s)
    if tx + d.textlength('teddywu.site', font=latin_s) > W - x:
        raise SystemExit('sub-line overflows the live area; shorten it or drop the size')
    d.text((x, 424), tail, font=cjk_s, fill=WARM, anchor='lm')
    d.text((tx, 425), 'teddywu.site', font=latin_s, fill=WARM, anchor='lm')

    r = 14
    cx, cy = W - x - 14, 564
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SIGNAL)

    img.save(OUT, optimize=True)
    print('wrote %s  (%d bytes)' % (os.path.relpath(OUT, ROOT), os.path.getsize(OUT)))


if __name__ == '__main__':
    main()

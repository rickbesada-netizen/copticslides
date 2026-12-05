"""OCR one PDF page of the Arabic Synaxarium (two book pages side by side, right page first).
Writes JSON lines: {"pdf": n, "half": "R"|"L", "header": "...", "text": "..."} for each half."""
import sys, json, subprocess, os, re
import numpy as np
from PIL import Image
pdf, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
tmp = f'/tmp/ocr_{n}'
subprocess.run(['pdftoppm', '-f', str(n), '-l', str(n), '-r', '300', '-gray', '-singlefile', pdf, tmp], check=True)
im = Image.open(tmp + '.pgm'); a = np.array(im) < 128
H, W = a.shape
# gutter: the emptiest column band near the middle
cols = a[int(H*.1):int(H*.9)].sum(0)
mid = W // 2; band = range(int(W*.4), int(W*.6))
g = min(band, key=lambda x: cols[max(0,x-8):x+8].sum())
res = []
for half, (x0, x1) in (('R', (g, W)), ('L', (0, g))):
    sub = a[:, x0:x1]
    rows = sub.sum(1)
    inkcols = np.where(sub.sum(0) > 3)[0]
    if len(inkcols) == 0: continue
    width = inkcols[-1] - inkcols[0]
    # horizontal rules: rows with a long run of ink (header rule near the top, footnote rule near the bottom)
    long_rows = [y for y in range(H) if rows[y] > width * .35]
    top_rule = next((y for y in long_rows if y < H * .2), None)
    foot_rule = next((y for y in long_rows if y > H * .55 and rows[y] < width * .7), None)
    y_body0 = (top_rule + 6) if top_rule else int(H * .1)
    y_body1 = foot_rule - 4 if foot_rule else int(H * .92)
    def ocr(y0, y1, psm):
        crop = im.crop((x0, max(0, y0), x1, min(H, y1)))
        p = f'{tmp}_{half}_{y0}.png'; crop.save(p)
        r = subprocess.run(['tesseract', p, '-', '-l', 'ara', '--psm', str(psm)], capture_output=True, text=True)
        os.remove(p); return r.stdout.strip()
    header = ocr(int(H * .03), top_rule if top_rule and top_rule > H * .05 else int(H * .1), 7)
    body = ocr(y_body0, y_body1, 4)
    # drop the page number line at the bottom (in ornate brackets)
    body = re.sub(r'\n[^\n]{0,12}$', '', body) if not foot_rule else body
    res.append({'pdf': n, 'half': half, 'header': header, 'text': body})
os.remove(tmp + '.pgm')
with open(out, 'a', encoding='utf-8') as f:
    for r in res: f.write(json.dumps(r, ensure_ascii=False) + '\n')

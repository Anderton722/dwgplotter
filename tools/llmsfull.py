"""Writes dist/llms-full.txt: the plain-text content of the home page and every English guide, for AI assistants.
  py tools/llmsfull.py   (run after the pages are built)"""
import html, pathlib, re
D = pathlib.Path('dist')
def text(page):
    s = (D / page).read_text(encoding='utf-8')
    m = re.search(r'<main\b.*?</main>', s, re.S)
    s = m.group(0) if m else s
    s = re.sub(r'(?s)<(script|style|svg|nav|noscript|form)\b.*?</\1>', '', s)
    s = re.sub(r'(?s)<button\b.*?</button>', '', s)
    s = re.sub(r'<h([1-3])[^>]*>', lambda m: '\n\n' + '#' * int(m[1]) + ' ', s)
    s = re.sub(r'<li[^>]*>', '\n- ', s); s = re.sub(r'<tr[^>]*>', '\n| ', s); s = re.sub(r'</t[dh]>', ' | ', s)
    s = re.sub(r'</(p|h[1-6]|ul|ol|table|figure|aside)>', '\n', s)
    s = html.unescape(re.sub(r'<[^>]+>', '', s))
    s = re.sub(r'[ \t]+', ' ', s); s = re.sub(r'\n[ \t]+', '\n', s)
    return re.sub(r'\n{3,}', '\n\n', s).strip()
slugs = [l.split('\t')[0] for l in pathlib.Path('pages/guides.tsv').read_text(encoding='utf-8').splitlines() if l.strip()]
slugs += ['free-dwg-viewers-compared', 'free-sample-dxf-files', 'about']
out = ['# DWG Plotter: full text of the English pages', '',
       '> DWG Plotter: free in-browser DWG/DXF viewer and PDF plotter, no upload, by Sean Anderton. https://dwgplotter.com/', '']
out += ['---', 'URL: https://dwgplotter.com/', '', text('plotter/index.html'), '']
for s in slugs:
    if (D / s / 'index.html').exists():
        out += ['---', f'URL: https://dwgplotter.com/{s}/', '', text(f'{s}/index.html'), '']
(D / 'llms-full.txt').write_text('\n'.join(out), encoding='utf-8')

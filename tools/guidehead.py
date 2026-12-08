"""Adds a visible 'Last updated' date and, on English guides, a short Key facts list right after a guide's <h1>.
  ... | py tools/guidehead.py <lang> <slug> <YYYY-MM-DD>"""
import sys, datetime
sys.stdin.reconfigure(encoding='utf-8'); sys.stdout.reconfigure(encoding='utf-8')
lang, slug, day = sys.argv[1:4]
body = sys.stdin.read()
d = datetime.date.fromisoformat(day)
LBL = {'en': 'Last updated', 'zh': '最后更新', 'es': 'Actualizado', 'fr': 'Mis à jour', 'de': 'Aktualisiert', 'it': 'Aggiornato', 'pt': 'Atualizado'}
shown = f'{d.year}年{d.month}月{d.day}日' if lang == 'zh' else f'{d.day} {d.strftime("%B")} {d.year}' if lang == 'en' else day
add = f'\n<p class="updated">{LBL.get(lang, LBL["en"])}: <time datetime="{day}">{shown}</time></p>'
if lang == 'en' and slug not in ('about', 'privacy'):
    add += ('\n<aside class="facts"><h2>Key facts</h2><ul>'
            '<li><strong>Price:</strong> free, no sign-up, no watermark, no daily limit.</li>'
            '<li><strong>Privacy:</strong> no upload. The drawing is read and plotted in your browser and never leaves your computer.</li>'
            '<li><strong>DWG versions:</strong> AutoCAD R14 (AC1014) to the 2018 format (AC1032, used by AutoCAD 2018 to 2026); R13 partly. DXF: model space.</li>'
            '<li><strong>File size:</strong> no fixed limit; it is set by your device\'s memory. Files over 3 MB can pause the page for a few seconds.</li>'
            '<li><strong>Output:</strong> vector PDF (each layout at its own sheet size), PNG or JPG; black and white or colour.</li>'
            '<li><strong>Works on:</strong> any modern browser on Windows, Mac, Linux, ChromeOS, Android or iPhone. Needs JavaScript.</li>'
            '</ul></aside>')
i = body.find('</h1>')
print(body[:i + 5] + add + body[i + 5:] if i >= 0 else add + body)

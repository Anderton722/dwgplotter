"""Pings IndexNow with the URLs whose source changed between two commits (used by the deploy workflow).
Usage: python tools/indexnow_changed.py <old-sha> <new-sha>
Page bodies map to their own URL; anything site-wide (templates, build, app) pings every sitemap URL."""
import json, re, subprocess, sys, urllib.request

KEY = '19b80853c466891e670ada0ac219a97b'  # public by design: served at /<key>.txt
SITE = 'https://dwgplotter.com'
sitemap = re.findall(r'<loc>([^<]+)</loc>', open('dist/sitemap.xml', encoding='utf-8').read())
old, new = sys.argv[1], sys.argv[2]
try:
    changed = subprocess.run(['git', 'diff', '--name-only', old, new], capture_output=True, text=True, check=True).stdout.split()
except subprocess.CalledProcessError:
    changed = ['build.sh']  # first push or unknown base: treat as site-wide
urls = set()
for f in changed:
    m = re.fullmatch(r'pages/(?:([a-z]{2})/)?([a-z0-9-]+)\.body\.html', f)
    if m:
        urls.add(f"{SITE}{'/' + m.group(1) if m.group(1) else ''}/{m.group(2)}/")
    elif f.startswith(('build.sh', 'pages/', 'plotter/', 'tools/ldjson', 'tools/prerender', 'tools/dropbox')):
        urls.update(sitemap)
urls = sorted(u for u in urls if u in sitemap)
if not urls:
    print('no indexable URLs changed'); sys.exit()
body = json.dumps({'host': 'dwgplotter.com', 'key': KEY, 'keyLocation': f'{SITE}/{KEY}.txt', 'urlList': urls}).encode()
r = urllib.request.urlopen(urllib.request.Request('https://api.indexnow.org/indexnow', body, {'Content-Type': 'application/json; charset=utf-8'}))
print(f'IndexNow: {len(urls)} URLs, HTTP {r.status}')

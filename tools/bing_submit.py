"""Submits the English sitemap URLs (plus llms.txt files) to Bing's URL Submission API (SubmitUrlBatch).
Key from env BING_API_KEY or the file given as argv[1]; does nothing quietly when there is no key."""
import json, os, re, sys, urllib.request
key = os.environ.get('BING_API_KEY', '').strip()
if not key and len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    key = open(sys.argv[1], encoding='utf-8').read().strip()
if not key:
    print('bing: no key, skipped'); sys.exit(0)
urls = [u for u in re.findall(r'<loc>([^<]+)</loc>', open('dist/sitemap.xml', encoding='utf-8').read()) if '/zh/' not in u]
urls += ['https://dwgplotter.com/llms.txt', 'https://dwgplotter.com/llms-full.txt']
req = urllib.request.Request('https://ssl.bing.com/webmaster/api.svc/json/SubmitUrlBatch?apikey=' + key,
                             json.dumps({'siteUrl': 'https://dwgplotter.com/', 'urlList': urls}).encode(), {'Content-Type': 'application/json; charset=utf-8'})
try:
    r = urllib.request.urlopen(req, timeout=30); print('bing:', len(urls), 'urls,', r.status)
except urllib.error.HTTPError as e:
    print('bing: HTTP', e.code, e.read().decode('utf-8', 'replace')[:200].replace(key, '***'))

"""Prints a <script type="application/ld+json"> block for the build (structured data for search engines).
  py tools/ldjson.py home <lang>      the app: SoftwareApplication + FAQPage, with the questions taken from plotter/i18n.js
  py tools/ldjson.py faq <body.html> <url> <home url> <title>
                                      a guide: BreadcrumbList (home > page), plus FAQPage from its <h3>question</h3><p>answer</p> pairs
The text always matches what the page shows, because it is read from the same source."""
import html, json, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOME = {'en': '/', 'es': '/es/', 'fr': '/fr/', 'de': '/de/', 'zh': '/zh/'}
APPS = {'dwg-viewer', 'dxf-viewer', 'dwg-to-pdf', 'dxf-to-pdf', 'dwg-to-png'}
ENTITY = 'DWG Plotter: free in-browser DWG/DXF viewer and PDF plotter, no upload, by Sean Anderton'
GITHUB = 'https://github.com/Anderton722/dwgplotter'
ORG = {'@type': 'Organization', '@id': 'https://dwgplotter.com/#org', 'name': 'DWG Plotter', 'url': 'https://dwgplotter.com/', 'description': ENTITY,
       'logo': 'https://dwgplotter.com/og.png', 'email': 'hello@dwgplotter.com', 'sameAs': [GITHUB], 'founder': {'@id': 'https://dwgplotter.com/about/#sean'}}
HL = {'en': 'en', 'es': 'es', 'fr': 'fr', 'de': 'de', 'zh': 'zh-Hans'}

def strip(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()

def faq(pairs):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]}

def out(obj):
    sys.stdout.reconfigure(encoding='utf-8')
    print('<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>')

def strings(lang):
    """The interface text for one language, read from plotter/i18n.js."""
    src = (ROOT / 'plotter' / 'i18n.js').read_text(encoding='utf-8')
    block = re.search(r'^const %s = \{(.*?)^\};' % lang, src, re.S | re.M).group(1)
    d = {k: re.sub(r"\\(.)", r'\1', v) for k, v in re.findall(r"'([\w.]+)':\s*'((?:[^'\\]|\\.)*)'", block)}
    d.update({k: re.sub(r"\\(.)", r'\1', v) for k, v in re.findall(r"(?<![\w'.])(\w+):\s*'((?:[^'\\]|\\.)*)'", block)})
    return d

def home(lang):
    d = strings(lang)
    url = 'https://dwgplotter.com' + HOME[lang]
    desc = ENTITY if lang == 'en' else strip(d['lead'])
    app = {'@type': ['WebApplication', 'SoftwareApplication'], '@id': 'https://dwgplotter.com/#app', 'name': 'DWG Plotter', 'url': url, 'description': desc,
           'applicationCategory': 'DesignApplication', 'operatingSystem': 'Any (web browser)', 'publisher': {'@id': 'https://dwgplotter.com/#org'}, 'sameAs': [GITHUB], 'browserRequirements': 'Requires JavaScript and WebAssembly', 'inLanguage': HL[lang],
           'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
           'license': 'https://www.gnu.org/licenses/gpl-3.0.html', 'image': 'https://dwgplotter.com/og.png',
           'author': {'@type': 'Person', '@id': 'https://dwgplotter.com/about/#sean', 'name': 'Sean Anderton', 'url': 'https://dwgplotter.com/about/'}, 'creator': {'@id': 'https://dwgplotter.com/about/#sean'},
           'featureList': [d[f'why.{i}t'].rstrip('.。') for i in range(1, 7)]}
    pairs = [(d[f'faq.{i}q'], d[f'faq.{i}a']) for i in range(1, 10) if f'faq.{i}q' in d]
    out({'@context': 'https://schema.org', '@graph': [ORG, app, faq(pairs)]})

def guide(path, url, home, title):
    body = pathlib.Path(path).read_text(encoding='utf-8')
    pairs = [(strip(q), strip(a)) for q, a in re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', body, re.S)]
    crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'DWG Plotter', 'item': home},
        {'@type': 'ListItem', 'position': 2, 'name': title, 'item': url}]}
    pairs = [(q, a) for q, a in pairs if q.rstrip().endswith(('?', '？'))][:4]  # SEO audit D6: real questions only, at most 4
    graph = [crumbs, {'@type': 'WebPage', '@id': url, 'url': url, 'name': strip(title), 'dateModified': os.environ.get('DATE_MOD', ''),
             'author': {'@id': 'https://dwgplotter.com/about/#sean'}, 'publisher': {'@id': 'https://dwgplotter.com/#org'}}] + ([faq(pairs)] if pairs else [])
    slug = url.rstrip('/').rsplit('/', 1)[-1]
    if slug in APPS:  # the guide is itself a way into the tool: describe the free web app too
        lead = re.search(r'<p class="lead">(.*?)</p>', body, re.S)
        lang = re.match(r'https://dwgplotter\.com/(es|fr|de|zh|it|pt)/', url)
        graph.append({'@type': ['WebApplication', 'SoftwareApplication'], 'name': strip(re.sub(r'<span[^>]*>.*?</span>', '', title)) or title, 'url': url,
                      'description': strip(lead.group(1)) if lead else title, 'applicationCategory': 'DesignApplication',
                      'operatingSystem': 'Any (web browser)', 'browserRequirements': 'Requires JavaScript and WebAssembly',
                      'inLanguage': HL.get(lang.group(1), lang.group(1)) if lang else 'en', 'isAccessibleForFree': True,
                      'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'image': 'https://dwgplotter.com/og.png'})
    out({'@context': 'https://schema.org', '@graph': graph})

if __name__ == '__main__':
    {'home': home, 'faq': guide}[sys.argv[1]](*sys.argv[2:])

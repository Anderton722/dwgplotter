#!/bin/sh
# Builds ./dist: the static site, ready to upload to Cloudflare Pages. Private drawings and Autodesk fonts are left out.
set -e
rm -rf dist && mkdir -p dist/vendor dist/fonts
cp -r plotter dist/plotter
cp engine.js dwgworker.js dxf.js shx.js pdfctx.js LICENSE NOTICE.md dist/
cp -r vendor/libredwg vendor/*.js vendor/*.json vendor/*.txt dist/vendor/
printf '/  /plotter/  200\n' > dist/_redirects
printf '/samples/  /free-sample-dxf-files/  301\n/samples  /free-sample-dxf-files/  301\n' >> dist/_redirects # folder of the pack's files; its index is the sample page
# 8 Dec 2026: twin pages merged (SEO audit D1): Chromebook into the Mac page, "not valid" into "won't open".
for l in '' /es /fr /de /zh /it /pt; do
  printf '%s/open-dwg-on-chromebook/  %s/open-dwg-on-mac/  301\n%s/drawing-file-is-not-valid/  %s/dwg-file-wont-open/  301\n' "$l" "$l" "$l" "$l" >> dist/_redirects
done
# 8 Dec 2026: the per-version AC pages were merged into /dwg-versions/ (LEARNING.md); old URLs 301 there.
for l in '' /es /fr /de /zh; do for v in 1015 1018 1021 1024 1027 1032; do
  printf '%s/ac%s/  %s/dwg-versions/  301\n%s/ac%s  %s/dwg-versions/  301\n' "$l" "$v" "$l" "$l" "$v" "$l" >> dist/_redirects
done; done
printf 'User-agent: *\nAllow: /\nSitemap: https://dwgplotter.com/sitemap.xml\n' > dist/robots.txt
# Bing Webmaster Tools ownership file, and the IndexNow key (tools/indexnow.py pings Bing with changed URLs).
printf '<?xml version="1.0"?>\n<users>\n\t<user>44853333A377467F39C328ADBCA36EA9</user>\n</users>\n' > dist/BingSiteAuth.xml
printf '19b80853c466891e670ada0ac219a97b' > dist/19b80853c466891e670ada0ac219a97b.txt
sh pages/make.sh dist
cp pages/pages.css dist/pages.css
cp pages/llms.txt dist/llms.txt # a plain summary of the site for AI assistants that recommend tools
cp -r img dist/img
cp -r pages/samples dist/samples # free sample pack (tools/make_pack.py)
# One copy of the app per language (/es/, /fr/, /de/, /zh/): same page, with the language set in <html lang>, its own title, description and hreflang links, and its text pre-filled.
HREFLANG='<link rel="alternate" hreflang="en" href="https://dwgplotter.com/">\n<link rel="alternate" hreflang="zh-Hans" href="https://dwgplotter.com/zh/">\n<link rel="alternate" hreflang="x-default" href="https://dwgplotter.com/">'
lang_page() { # code, html lang, title, description, og title, og description, column of pages/guides.tsv
  mkdir -p "dist/$1"; py tools/ldjson.py home "$1" > dist/.ld.html
  sed -e "/<!--LDJSON-->/{r dist/.ld.html" -e "d}" -e "s#^<meta property=\"og:url\" content=\".*\">#<meta property=\"og:url\" content=\"https://dwgplotter.com/$1/\">#" \
      -e "s#^<html lang=\"en\">#<html lang=\"$2\">#" -e "s#^<title>.*</title>#<title>$3</title>#" \
      -e "s#^<meta name=\"description\" content=\".*\">#<meta name=\"description\" content=\"$4\">#" \
      -e "s#^<link rel=\"canonical\" href=\".*\">#<link rel=\"canonical\" href=\"https://dwgplotter.com/$1/\">#" \
      -e "s#^<meta property=\"og:title\" content=\".*\">#<meta property=\"og:title\" content=\"$5\">#" \
      -e "s#^<meta property=\"og:description\" content=\".*\">#<meta property=\"og:description\" content=\"$6\">#" \
      -e "s#<!--HREFLANG-->#$HREFLANG#" plotter/index.html > "dist/$1/index.html"
  guides "$7" "/$1" > dist/.gl.html; sed -i -e "/<!--GUIDES-->/{r dist/.gl.html" -e "d}" "dist/$1/index.html"
  py tools/prerender.py "$1" "dist/$1/index.html" # the text is in the HTML for search engines, not only filled in by the script
  sed -i '/<noscript class="en-only">/d' "dist/$1/index.html" # the no-JS summary is English
}
guides() { # column of pages/guides.tsv, language prefix: the home page's list of guides
  tr -d '\r' < pages/guides.tsv | awk -F'\t' -v c="$1" -v p="$2" '{ printf "        <li><a href=\"%s/%s/\">%s</a></li>\n", p, $1, $c }'
}
py tools/ldjson.py home en > dist/.ld.html
sed -i -e "s#<!--HREFLANG-->#$HREFLANG#" -e "/<!--LDJSON-->/{r dist/.ld.html" -e "d}" dist/plotter/index.html
guides 2 "" > dist/.gl.html; sed -i -e "/<!--GUIDES-->/{r dist/.gl.html" -e "d}" dist/plotter/index.html
lang_page es es "Convertidor de DWG a PDF – Gratis, online, sin subir archivos" "Convierte DWG y DXF a PDF gratis en tu navegador. Abre archivos DWG sin AutoCAD. Las presentaciones se imprimen tal como están dibujadas y no se sube nada." "Convertidor de DWG a PDF – Gratis, online, sin subir archivos" "Abre dibujos DWG y DXF sin AutoCAD y guárdalos como PDF. No se sube nada." 3
lang_page fr fr "Convertisseur DWG en PDF – Gratuit, en ligne, sans envoi" "Convertissez DWG et DXF en PDF gratuitement dans votre navigateur. Ouvrez des DWG sans AutoCAD. Présentations tracées telles que dessinées, rien n'est envoyé." "Convertisseur DWG en PDF – Gratuit, en ligne, sans envoi de fichier" "Ouvrez des dessins DWG et DXF sans AutoCAD et enregistrez-les en PDF. Rien n'est envoyé." 4
lang_page de de "DWG-in-PDF-Konverter – Kostenlos, online, ohne Upload" "DWG- und DXF-Zeichnungen kostenlos im Browser in PDF umwandeln. DWG ohne AutoCAD öffnen. Layouts wie gezeichnet drucken, nichts wird hochgeladen." "DWG-in-PDF-Konverter – Kostenlos, online, ohne Upload" "DWG- und DXF-Zeichnungen ohne AutoCAD öffnen und als PDF speichern. Nichts wird hochgeladen." 5
lang_page zh zh-Hans "DWG 转 PDF 在线转换 · CAD 在线看图 – 免费，无需上传 | DWG Plotter" "在浏览器中免费将 DWG 和 DXF 图纸转为 PDF，或在线看图。无需 AutoCAD、无需安装，电脑和手机都能用。布局按原样打印，不上传任何内容。" "DWG 转 PDF 在线转换器 – 免费，无需上传" "无需 AutoCAD 即可打开 DWG 和 DXF 图纸并保存为 PDF。不上传任何内容。" 6
{ printf '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  printf '<url><loc>https://dwgplotter.com/</loc></url>\n'
  SLUGS="$(tr -d '\r' < pages/guides.tsv | cut -f1) about privacy $(grep -o '^page en ac[0-9]*' pages/versions.sh | cut -d' ' -f3)"
  SLUGS="$SLUGS free-sample-dxf-files"
  printf '<url><loc>https://dwgplotter.com/free-dwg-viewers-compared/</loc></url>\n' # English only
  for p in zh $SLUGS; do printf '<url><loc>https://dwgplotter.com/%s/</loc></url>\n' "$p"; done
  for p in $SLUGS; do printf '<url><loc>https://dwgplotter.com/zh/%s/</loc></url>\n' "$p"; done # only English and Chinese guides are indexed (LEARNING.md, 8 Dec)
  printf '</urlset>\n'; } > dist/sitemap.xml
rm -f dist/.ld.html dist/.gl.html
cp pages/version-check.js pages/handoff.js dist/
[ -f og.png ] && cp og.png dist/og.png
# Machine-translated guides in es/fr/de/it/pt stay for visitors but are noindexed (Google rated bulk translations low value; LEARNING.md 8 Dec). Their home pages stay indexed.
for l in es fr de; do sed -i 's#</head>#<meta name="robots" content="noindex, follow">\n</head>#' dist/$l/index.html; done # D2: <50 visitors/28 d each (GA4 10 Nov-7 Dec: es 9, fr 2, de 2)
for l in es fr de it pt; do find dist/$l -mindepth 2 -name index.html -exec sed -i 's#</head>#<meta name="robots" content="noindex, follow">\n</head>#' {} +; done
# Google AdSense: account tag and Auto ads script on every page, and ads.txt authorising the account.
ADS='ca-pub-5758232042156871'
py tools/ads.py "$ADS" # account tag; ad script loads after first interaction (D7)
printf 'google.com, pub-5758232042156871, DIRECT, f08c47fec0942fa0\n' > dist/ads.txt
# Google Analytics 4 (with consent defaults for the EEA, UK and Switzerland) before </head> on every page.
py -c "import pathlib,sys; t=pathlib.Path('pages/ga4.html').read_text(encoding='utf-8'); [p.write_text(p.read_text(encoding='utf-8').replace('</head>', t+'</head>',1), encoding='utf-8') for p in pathlib.Path('dist').rglob('*.html')]"
echo "built dist: $(find dist -type f | wc -l) files, $(du -sh dist | cut -f1)"
py tools/llmsfull.py # dist/llms-full.txt: plain text of the English pages for AI assistants

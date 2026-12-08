"""Adds the AdSense account tag to every built page except the Chinese ones, and loads the ad script only after the
visitor first scrolls, taps or presses a key (or after 5 s), so it never competes with the page's first paint (SEO audit D7).
Run by build.sh: py tools/ads.py ca-pub-..."""
import pathlib, sys
ads = sys.argv[1]
tag = (f'<meta name="google-adsense-account" content="{ads}">\n'
       '<script>(function(){var d=0;function l(){if(d)return;d=1;var s=document.createElement("script");s.async=1;s.crossOrigin="anonymous";'
       f's.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ads}";document.head.appendChild(s);}}'
       '["scroll","pointerdown","keydown","touchstart"].forEach(function(e){addEventListener(e,l,{once:true,passive:true})});setTimeout(l,5000);})();</script>\n')
for p in pathlib.Path('dist').rglob('*.html'):
    if p.parts[1] == 'zh':
        continue
    t = p.read_text(encoding='utf-8')
    p.write_text(t.replace('</head>', tag + '</head>', 1), encoding='utf-8')

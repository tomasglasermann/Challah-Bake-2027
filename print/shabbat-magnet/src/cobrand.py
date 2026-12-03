import re
p = '/tmp/claude-0/-home-user-Challah-Bake-2027/29dbb8e2-bfa0-5669-87bf-17cbd53d0ffe/scratchpad/magnet/build.py'
s = open(p).read()

# ---- header markup: co-branded logos on top, title, meta
old_h = s[s.index('  <div class="htxt">'):s.index('</header>')]
new_h = '''  <div class="htxt">
    <div class="logos">
      <p class="hb"><img src="{A}/marjcc-logo-white.png" alt="MARJCC"><span>HEBRAICA</span></p>
      <i class="vr"></i>
      <img class="vic" src="assets/vicenza-miami-gold.png" alt="Vicenza Miami Deluxe">
    </div>
    <h1 class="title">Shabbat Candle Lighting</h1>
    <p class="meta">Aventura · Miami<b>◆</b>Feb 2027 – Feb 2028<b>◆</b><span class="he" dir="rtl">תשפ״ז–תשפ״ח</span></p>
  </div>
'''
s = s.replace(old_h, new_h)

# ---- footer markup back to velvet, centred
old_f = s[s.index('<footer class="foot">'):s.index('</footer>') + len('</footer>')]
new_f = '''<footer class="foot">
  <p class="r"><b>Shabbat Shalom <span class="he2">· שבת שלום</span></b><span class="url">Challah Bake 2027 · marjcc.org/challahbake</span></p>
</footer>'''
s = s.replace(old_f, new_f)

# ---- CSS: replace header text + footer blocks
css_start = s.index('.htxt{{')
css_end = s.index('/* tables */')
s = s[:css_start] + '''.htxt{{position:absolute;left:0;right:0;top:.2in;display:flex;flex-direction:column;align-items:center;text-align:center}}
.logos{{display:flex;align-items:center;gap:9pt;height:.5in}}
.hb{{display:flex;align-items:center;gap:4pt;color:#fff}}
.hb img{{height:.2in;display:block}}
.hb span{{font:700 8.4pt/1 Roboto;border-left:.7pt solid currentColor;padding-left:4pt;letter-spacing:.01em}}
.vr{{width:.6pt;height:.38in;background:linear-gradient(180deg,transparent,var(--gold2),transparent)}}
.vic{{height:.5in;display:block}}
.title{{font:400 21pt/1 Rakkas;margin-top:4pt;background:linear-gradient(180deg,var(--hi) 10%,var(--gold3) 45%,var(--gold) 78%,#9c6c22);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 1.1pt 0 rgba(20,4,8,.65))}}
.meta{{margin-top:3pt;font:500 6pt/1 "Reem Kufi";letter-spacing:.06em;color:var(--sand)}}
.meta b{{color:var(--gold2);font-weight:500;margin:0 3pt}}
.meta .he{{font:500 6.6pt/1 "Frank Ruhl Libre";letter-spacing:0}}
''' + s[css_end:]

fs = s.index('.foot{{')
fe = s.index('</style>')
s = s[:fs] + '''.foot{{position:absolute;left:0;right:0;bottom:0;height:.55in;background:linear-gradient(180deg,var(--vel),var(--vel3));display:flex;align-items:center;justify-content:center;padding-bottom:.11in}}
.foot::before{{content:"";position:absolute;left:0;right:0;top:0;height:.035in;background:linear-gradient(90deg,#8e6220,var(--gold3) 30%,var(--hi) 50%,var(--gold3) 70%,#8e6220)}}
.foot .r{{text-align:center}}
.foot .r b{{display:block;font:400 11pt/1 Rakkas;color:var(--gold3)}}
.foot .he2{{font:500 9pt/1 "Frank Ruhl Libre";color:var(--gold2)}}
.foot .url{{display:block;margin-top:2pt;font:500 5.4pt/1 "Reem Kufi";letter-spacing:.08em;color:var(--sand)}}
''' + s[fe:]

# header taller, table geometry
s = s.replace('.head{{position:absolute;left:0;right:0;top:0;height:1.3in;', '.head{{position:absolute;left:0;right:0;top:0;height:1.4in;')
s = s.replace('.scal{{position:absolute;left:0;right:0;top:1.3in;', '.scal{{position:absolute;left:0;right:0;top:1.4in;')
s = s.replace('top:1.47in;display:grid', 'top:1.57in;display:grid')
s = s.replace('td{{height:7.8pt;', 'td{{height:8.1pt;')
s = s.replace('bottom:.94in;font:400 4.6pt', 'bottom:.62in;font:400 4.6pt')
open(p, 'w').write(s)
s = open(p).read()
a = "center/.42in auto;opacity:.22}}"
assert a in s
s = s.replace(a, "center/.42in auto;opacity:.24;-webkit-mask:radial-gradient(ellipse 34% 48% at 50% 30%,transparent 60%,#000 100%);mask:radial-gradient(ellipse 34% 48% at 50% 30%,transparent 60%,#000 100%)}}")
open(p, 'w').write(s)

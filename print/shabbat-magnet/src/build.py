"""Render the Shabbat-times fridge magnet (4x6 in + 0.125 in bleed) as HTML."""
import json, sys, html
rows = json.load(open(sys.argv[1]))
out = sys.argv[2]

RENAME = {
    'Pesach · 2nd night': 'Pesach II', 'Erev Pesach': 'Erev Pesach',
    'Rosh Hashanah II': 'Rosh Hashanah II', 'Yom Kippur': 'Erev Yom Kippur',
    'Sukkot II': 'Sukkot II', 'Simchat Torah': 'Simchat Torah',
    'Pesach · 7th day': 'Pesach VII', 'Pesach · 8th day': 'Pesach VIII',
}
FRIENDLY = {"Sh'lach": "Sh’lach", "Beha'alotcha": "Beha’alotcha", "Re'eh": "Re’eh", "Ha'azinu": "Ha’azinu"}

def row_html(r, prev_month):
    month = r['date'].split()[0]
    cls = ['hol' if r['kind'] == 'holiday' else 'sh']
    if prev_month and month != prev_month: cls.append('newm')
    name = RENAME.get(r['name'], r['name']); name = FRIENDLY.get(name, name)
    is_yt = r['kind'] == 'holiday' or name.startswith(('Erev', 'Shabbat Pesach', 'Shavuot'))
    if is_yt and r['kind'] != 'holiday': cls.append('yt')
    dow = f'<b class="dow">{r["dow"]}</b>' if r.get('dow') else ''
    note = f'<span class="note">{html.escape(r["note"])}</span>' if r['note'] else ''
    return (f'<tr class="{" ".join(cls)}"><td class="d">{r["date"]}</td>'
            f'<td class="n">{dow}{html.escape(name)}{note}</td>'
            f'<td class="c">{r["candles"].replace("*", "<sup>*</sup>")}</td><td class="h">{r["havdalah"]}</td></tr>'), month

def table(rs):
    body, pm = [], None
    for r in rs:
        h, pm = row_html(r, pm); body.append(h)
    return ('<table><thead><tr><th class="d">Date</th><th class="n">Parashah · Holiday</th>'
            '<th class="c">Candles</th><th class="h">Havdalah</th></tr></thead><tbody>' + ''.join(body) + '</tbody></table>')

half = (len(rows) + 1) // 2
A = '../../site/assets'
doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Shabbat Times Magnet</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rakkas&family=Reem+Kufi:wght@400;500;600;700&family=Roboto+Condensed:wght@400;500;700&family=Roboto:wght@400;500;700&family=Frank+Ruhl+Libre:wght@500;700&display=block" rel="stylesheet">
<style>
@page{{size:4.25in 6.25in;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--vel:#5E1427;--vel2:#47101E;--vel3:#22060D;--gold:#C99A3B;--gold2:#E2BE6E;--gold3:#F1CF7E;--hi:#FBEBB5;--sand:#F1E6D0;--paper:#FBF5E8;--ink:#2B1216;--henna:#B4532A;--zel:#26677E}}
html,body{{width:4.25in;height:6.25in;background:var(--paper)}}
body{{-webkit-print-color-adjust:exact;print-color-adjust:exact;font-family:Roboto,sans-serif;color:var(--ink);position:relative;overflow:hidden}}
/* header */
.head{{position:absolute;left:0;right:0;top:0;height:1.4in;background:radial-gradient(ellipse 70% 120% at 50% 0,#7a1b33 0,var(--vel) 45%,var(--vel2) 100%);overflow:hidden}}
.head::before{{content:"";position:absolute;inset:0;background:url({A}/zellige.svg) center/.42in auto;opacity:.24;-webkit-mask:radial-gradient(ellipse 34% 48% at 50% 30%,transparent 60%,#000 100%);mask:radial-gradient(ellipse 34% 48% at 50% 30%,transparent 60%,#000 100%)}}
.head::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:.06in;background:linear-gradient(90deg,#8e6220,var(--gold3) 30%,var(--hi) 50%,var(--gold3) 70%,#8e6220)}}
.scal{{position:absolute;left:0;right:0;top:1.4in;height:.09in;background:radial-gradient(circle at 50% 0,var(--vel2) .045in,transparent .05in) 0 0/.12in .09in repeat-x}}
.lant{{position:absolute;top:.0in;width:.30in}}
.lant::before{{content:"";position:absolute;left:50%;top:-.2in;height:.32in;border-left:.6pt dashed var(--gold);transform:translateX(-50%)}}
.lant img{{display:block;width:100%;margin-top:.12in;filter:drop-shadow(0 0 6pt rgba(241,207,126,.7))}}
.l1{{left:.33in}}.l2{{right:.33in}}.l1 img{{margin-top:.18in}}.l2 img{{margin-top:.18in}}
.htxt{{position:absolute;left:0;right:0;top:.17in;display:flex;flex-direction:column;align-items:center;text-align:center}}
.logos{{display:flex;align-items:center;gap:10pt;height:.58in}}
.hb{{display:flex;align-items:center;gap:4pt;color:#fff}}
.hb img{{height:.22in;display:block}}
.hb span{{font:700 9.2pt/1 Roboto;border-left:.7pt solid currentColor;padding-left:4pt;letter-spacing:.01em}}
.vr{{width:.6pt;height:.44in;background:linear-gradient(180deg,transparent,var(--gold2),transparent)}}
.vic{{height:.58in;display:block}}
.title{{font:400 21pt/1 Rakkas;margin-top:4pt;background:linear-gradient(180deg,var(--hi) 10%,var(--gold3) 45%,var(--gold) 78%,#9c6c22);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 1.1pt 0 rgba(20,4,8,.65))}}
.meta{{margin-top:3pt;font:500 6pt/1 "Reem Kufi";letter-spacing:.06em;color:var(--sand)}}
.meta b{{color:var(--gold2);font-weight:500;margin:0 3pt}}
.meta .he{{font:500 6.6pt/1 "Frank Ruhl Libre";letter-spacing:0}}
/* tables */
.cols{{position:absolute;left:.25in;right:.25in;top:1.57in;display:grid;grid-template-columns:1fr 1fr;gap:.1in}}
table{{width:100%;border-collapse:collapse;table-layout:fixed}}
th{{font:700 4.1pt/1 "Reem Kufi";letter-spacing:.04em;text-transform:uppercase;color:var(--vel);padding:0 0 2.6pt;border-bottom:.8pt solid var(--gold);text-align:left}}
td{{height:8.55pt;font:400 6.15pt/1 "Roboto Condensed";white-space:nowrap;overflow:hidden;padding:0;border-bottom:.3pt solid rgba(201,154,59,.28)}}
.d{{width:19%}}.n{{width:45%}}.c{{width:18%;text-align:right}}.h{{width:18%;text-align:right;padding-right:1pt}}
th.c,th.h{{text-align:right;letter-spacing:0;font-size:3.9pt}}th.c{{padding-right:2.5pt}}
td.d{{font-weight:700;color:var(--vel)}}
td.n{{padding-left:1pt;text-overflow:ellipsis}}
td.c{{font:700 6.5pt/1 Roboto;color:var(--vel);font-variant-numeric:tabular-nums}}
td.h{{font:400 6.3pt/1 Roboto;color:#6b4a3e;font-variant-numeric:tabular-nums}}
td sup{{font-size:4.6pt;color:var(--henna);vertical-align:2pt;margin-left:.3pt}}
tr.newm td{{border-top:.7pt solid rgba(94,20,39,.45)}}
tr.yt td.n{{color:var(--henna);font-weight:700}}
tr.hol td{{background:linear-gradient(90deg,rgba(226,190,110,.38),rgba(226,190,110,.22))}}
tr.hol td.n{{color:var(--henna);font-weight:700}}
tr.hol td.d{{color:var(--henna)}}
.dow{{display:inline-block;font:700 4.4pt/1 "Reem Kufi";letter-spacing:.06em;text-transform:uppercase;color:#fff;background:var(--henna);border-radius:2pt;padding:1pt 1.6pt .8pt;margin-right:2pt;vertical-align:.4pt}}
.note{{display:inline-block;margin-left:2pt;font:700 4.6pt/1 "Reem Kufi";color:var(--zel);vertical-align:.4pt}}
/* notes + footer */
.notes{{position:absolute;left:.25in;right:.25in;bottom:.62in;font:400 4.6pt/1.4 Roboto;color:#6b4a3e;text-align:center}}
.notes b{{color:var(--vel)}}
.notes sup{{color:var(--henna);font-weight:700}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:.55in;background:linear-gradient(180deg,var(--vel),var(--vel3));display:flex;align-items:center;justify-content:center;padding-bottom:.11in}}
.foot::before{{content:"";position:absolute;left:0;right:0;top:0;height:.035in;background:linear-gradient(90deg,#8e6220,var(--gold3) 30%,var(--hi) 50%,var(--gold3) 70%,#8e6220)}}
.foot .r{{text-align:center}}
.foot .r b{{display:block;font:400 11pt/1 Rakkas;color:var(--gold3)}}
.foot .he2{{font:500 9pt/1 "Frank Ruhl Libre";color:var(--gold2)}}
.foot .url{{display:block;margin-top:2pt;font:500 5.4pt/1 "Reem Kufi";letter-spacing:.08em;color:var(--sand)}}
</style></head><body>
<header class="head">
  <div class="lant l1"><img src="{A}/lantern.svg" alt=""></div>
  <div class="lant l2"><img src="{A}/lantern.svg" alt=""></div>
  <div class="htxt">
    <div class="logos">
      <p class="hb"><img src="{A}/marjcc-logo-white.png" alt="MARJCC"><span>HEBRAICA</span></p>
      <i class="vr"></i>
      <img class="vic" src="assets/vicenza-miami-gold.png" alt="Vicenza Miami Deluxe">
    </div>
    <h1 class="title">Shabbat Candle Lighting</h1>
    <p class="meta">Aventura · Miami<b>◆</b>Feb 2027 – Feb 2028<b>◆</b><span class="he" dir="rtl">תשפ״ז–תשפ״ח</span></p>
  </div>
</header>
<div class="scal"></div>
<main class="cols">{table(rows[:half])}{table(rows[half:])}</main>
<p class="notes"><b>Candles</b> 18 min before sunset on Friday · <b>Havdalah</b> at nightfall on Saturday · Times for Aventura, FL.<br>
Highlighted rows are holidays · <sup>*</sup> Light from an existing flame, not before this time · Chanukah: 1st candle before Shabbat candles.</p>
<footer class="foot">
  <p class="r"><b>Shabbat Shalom <span class="he2">· שבת שלום</span></b><span class="url">Challah Bake 2027 · marjcc.org/challahbake</span></p>
</footer>
</body></html>'''
open(out, 'w').write(doc)
print('rows', len(rows), 'per col', half)

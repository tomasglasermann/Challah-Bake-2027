p = '/tmp/claude-0/-home-user-Challah-Bake-2027/29dbb8e2-bfa0-5669-87bf-17cbd53d0ffe/scratchpad/magnet/build.py'
s = open(p).read()
R = [
    ("td{{height:8.62pt;", "td{{height:7.95pt;"),
    ("bottom:.585in;font:400 4.6pt/1.4 Roboto", "bottom:.875in;font:400 4.6pt/1.4 Roboto"),
    # footer: white band so both full-colour logos sit on white
    (".foot{{position:absolute;left:0;right:0;bottom:0;height:.52in;background:linear-gradient(180deg,var(--vel),var(--vel3));display:flex;align-items:center;justify-content:space-between;padding:0 .3in .07in}}",
     ".foot{{position:absolute;left:0;right:0;bottom:0;height:.8in;background:#fff;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:.03in .3in .125in}}"),
    (".brand{{display:flex;align-items:center;gap:5pt;color:var(--sand)}}.brand img{{height:.19in;display:block}}",
     ".brand{{display:flex;align-items:center;gap:5pt;color:var(--vel);justify-self:start}}.brand img{{height:.24in;display:block}}"),
    (".foot .r{{text-align:right;font:500 5.2pt/1.25 \"Reem Kufi\";color:var(--sand)}}",
     ".foot .r{{text-align:center;font:500 5.4pt/1.3 \"Reem Kufi\";color:var(--vel)}}"),
    (".foot .r b{{display:block;font:400 9pt/1 Rakkas;color:var(--gold3);font-weight:400}}",
     ".foot .r b{{display:block;font:400 10pt/1 Rakkas;color:var(--vel);font-weight:400;margin-bottom:1pt}}"),
    (".foot .r span{{color:var(--gold2)}}",
     ".foot .r span{{color:#8e6220}}.spon{{justify-self:end;display:flex;flex-direction:column;align-items:center;gap:2pt}}"
     ".spon small{{font:600 4.2pt/1 \"Reem Kufi\";letter-spacing:.14em;text-transform:uppercase;color:#8e6220}}.spon img{{height:.5in;display:block}}"),
    ("""  <p class="brand"><img src="{A}/marjcc-logo-white.png" alt="MARJCC"><span>HEBRAICA</span></p>
  <p class="r"><b>Shabbat Shalom!</b><span>marjcc.org/challahbake</span></p>""",
     """  <p class="brand"><img src="assets/marjcc-logo-color.png" alt="MARJCC"><span>HEBRAICA</span></p>
  <p class="r"><b>Shabbat Shalom!</b><span>marjcc.org/challahbake</span></p>
  <div class="spon"><small>Sponsored by</small><img src="assets/vicenza-miami-logo.png" alt="Vicenza Miami Deluxe"></div>"""),
]
for a, b in R:
    assert a in s, a
    s = s.replace(a, b)
open(p, 'w').write(s)

p = '/tmp/claude-0/-home-user-Challah-Bake-2027/29dbb8e2-bfa0-5669-87bf-17cbd53d0ffe/scratchpad/magnet/build.py'
s = open(p).read()
R = [
    ('''      <p class="hb"><img src="{A}/marjcc-logo-white.png" alt="MARJCC"><span>HEBRAICA</span></p>
      <i class="vr"></i>
''', ''),
    ('.logos{{display:flex;align-items:center;gap:10pt;height:.58in}}', '.logos{{display:flex;align-items:center;height:.62in}}'),
    ('.vic{{height:.58in;display:block}}', '.vic{{height:.62in;display:block}}'),
    ('''  <p class="r"><b>Shabbat Shalom <span class="he2">· שבת שלום</span></b><span class="url">Challah Bake 2027 · marjcc.org/challahbake</span></p>''',
     '''  <p class="hb"><img src="{A}/marjcc-logo-white.png" alt="MARJCC"><span>HEBRAICA</span></p>
  <p class="r"><b>Shabbat Shalom <span class="he2">· שבת שלום</span></b><span class="url">Challah Bake 2027 · marjcc.org/challahbake</span></p>'''),
    ('display:flex;align-items:center;justify-content:center;padding-bottom:.11in}}',
     'display:flex;align-items:center;justify-content:space-between;padding:0 .32in .11in}}'),
    ('.foot .r{{text-align:center}}', '.foot .r{{text-align:right}}'),
]
for a, b in R:
    assert a in s, a
    s = s.replace(a, b)
open(p, 'w').write(s)

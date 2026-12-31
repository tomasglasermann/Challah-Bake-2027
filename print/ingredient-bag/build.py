#!/usr/bin/env python3
"""Build bag.html: ingredient bag, 6x9 in face + 1/8 in bleed (6.25x9.25 in).
Page 1 front (clear window inside the arch), page 2 back, page 3 window mask for the printer.
SVG units: 1 unit = 0.01 in, viewBox 0 0 625 925; trim is 12.5 units inside each edge."""
import math, os

W, H = 625, 925
CX = W / 2


def f(v):
    return f"{v:.1f}".rstrip('0').rstrip('.')


def lobed_arch(L, R, spring, height, base, lobes=6, bump=0.62, close=True):
    """Keel arch (bezier sides meeting in a point) with outward scallops."""
    cx = (L + R) / 2
    w = R - L
    top = spring - height

    def bez(p0, p1, p2, p3, t):
        u = 1 - t
        return tuple(u**3*p0[i] + 3*u*u*t*p1[i] + 3*u*t*t*p2[i] + t**3*p3[i] for i in (0, 1))

    lp = [(L, spring), (L, spring - height*.72), (cx - w*.16, top + height*.22), (cx, top)]
    left = [bez(*lp, i/lobes) for i in range(lobes + 1)]
    right = [(2*cx - x, y) for x, y in left[::-1]]
    d = [f"M{f(L)} {f(base)}", f"L{f(L)} {f(spring)}"]
    for pts in (left, right):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            r = math.hypot(x1 - x0, y1 - y0) * bump
            d.append(f"A{f(r)} {f(r)} 0 0 1 {f(x1)} {f(y1)}")
    d.append(f"L{f(R)} {f(base)}")
    if close:
        d.append("Z")
    return " ".join(d)


GOLD_DEFS = '''
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FBEBB5"/><stop offset=".45" stop-color="#E2BE6E"/><stop offset=".72" stop-color="#C99A3B"/><stop offset="1" stop-color="#8E6220"/></linearGradient>
  <linearGradient id="gv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF3CC"/><stop offset=".45" stop-color="#F1CF7E"/><stop offset=".8" stop-color="#C99A3B"/><stop offset="1" stop-color="#9A6B22"/></linearGradient>
  <linearGradient id="gh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9A6B22"/><stop offset=".18" stop-color="#C99A3B"/><stop offset=".36" stop-color="#F1CF7E"/><stop offset=".5" stop-color="#FFF3CC"/><stop offset=".64" stop-color="#F1CF7E"/><stop offset=".82" stop-color="#C99A3B"/><stop offset="1" stop-color="#9A6B22"/></linearGradient>
  <radialGradient id="bgv" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#701A32"/><stop offset=".55" stop-color="#5E1427"/><stop offset="1" stop-color="#3E0C1A"/></radialGradient>
  <radialGradient id="bowlg" cx=".38" cy=".3" r=".9"><stop offset="0" stop-color="#7A1E37"/><stop offset=".6" stop-color="#55122A"/><stop offset="1" stop-color="#2E0913"/></radialGradient>
  <pattern id="dia" width="40" height="56" patternUnits="userSpaceOnUse"><path d="M20 0 L40 28 L20 56 L0 28 Z" fill="none" stroke="#C99A3B" stroke-width=".7" stroke-opacity=".28"/></pattern>
  <pattern id="ogee" width="46" height="58" patternUnits="userSpaceOnUse" x="__OGX__" y="__OGY__">
    <path d="M23 0 C 23 11, 46 15, 46 29 C 46 43, 23 47, 23 58 M23 0 C 23 11, 0 15, 0 29 C 0 43, 23 47, 23 58" fill="none" stroke="__OGC__" stroke-width="__OGW__" stroke-linecap="round"/>
    <circle cx="23" cy="0" r="__OGD__" fill="__OGC__"/><circle cx="0" cy="29" r="__OGD__" fill="__OGC__"/><circle cx="46" cy="29" r="__OGD__" fill="__OGC__"/><circle cx="23" cy="58" r="__OGD__" fill="__OGC__"/>
  </pattern>
  <g id="rosette"><g fill="#C99A3B"><circle cx="0" cy="-6.2" r="3.4"/><circle cx="5.9" cy="-1.9" r="3.4"/><circle cx="3.6" cy="5" r="3.4"/><circle cx="-3.6" cy="5" r="3.4"/><circle cx="-5.9" cy="-1.9" r="3.4"/><circle r="3.6"/></g><circle r="2.1" fill="#4A0F1F"/></g>
'''


def ogee_pattern(pid, x, y, color, width, dot):
    return (GOLD_DEFS.split('<pattern id="ogee"')[1].split('</pattern>')[0]
            .replace('__OGX__', str(x)).replace('__OGY__', str(y))
            .replace('__OGC__', color).replace('__OGW__', str(width)).replace('__OGD__', str(dot)))


def ogee_def(pid, x, y, color, width, dot):
    return f'<pattern id="{pid}"' + ogee_pattern(pid, x, y, color, width, dot) + '</pattern>'


BASE_DEFS = GOLD_DEFS.split('<pattern id="ogee"')[0] + '</pattern>'.join(GOLD_DEFS.split('<pattern id="ogee"')[1].split('</pattern>')[1:])

# ---------- shared ornaments ----------

def zipper_band():
    s = ['<path d="M0 146 H625" stroke="url(#gh)" stroke-width="1.6"/>', '<path d="M0 151 H625" stroke="url(#gh)" stroke-width=".7" opacity=".8"/>']
    d = ["M0 155"]
    step = 625 / 20
    for i in range(20):
        d.append(f"q {f(step/2)} 24 {f(step)} 0")
    s.append(f'<path d="{" ".join(d)}" fill="none" stroke="url(#gh)" stroke-width="1.7"/>')
    for i in range(21):
        x = i * step
        s.append(f'<path d="M{f(x)} 158 l3.4 5 -3.4 5 -3.4 -5z" fill="#E2BE6E"/>')
    for i in range(20):
        x = i * step + step / 2
        s.append(f'<circle cx="{f(x)}" cy="186" r="1.8" fill="#C99A3B"/>')
    return "\n".join(s)


def corner_panels(pid):
    out = []
    for side in (-1, 1):
        cxp = 40 if side < 0 else 585
        L, R = cxp - 95, cxp + 95
        d = lobed_arch(L, R, 840, 64, 950, lobes=4, bump=.6)
        d2 = lobed_arch(L + 13, R - 13, 846, 56, 950, lobes=4, bump=.6)
        out.append(f'<path d="{d}" fill="#3A0B17"/>')
        out.append(f'<path d="{d2}" fill="url(#{pid})" opacity=".55"/>')
        out.append(f'<path d="{d}" fill="none" stroke="url(#g)" stroke-width="3"/>')
        out.append(f'<path d="{d2}" fill="none" stroke="url(#g)" stroke-width="1.3"/>')
    return "\n".join(out)


def wheat_symbol():
    grains = []
    for i in range(8):
        y = -40 - i * 13
        xo = 3 + i * 1.9
        for sgn in (-1, 1):
            ang = -26 * sgn + i * 1.5
            gx = xo + sgn * 6.5
            grains.append(f'<path d="M0 -12 C 6 -6, 6 6, 0 12 C -6 6, -6 -6, 0 -12 Z" transform="translate({f(gx)} {f(y)}) rotate({f(ang)})" style="fill:var(--wf,url(#g));stroke:var(--ws,#8E6220)" stroke-width=".7"/>')
            grains.append(f'<path d="M{f(gx)} {f(y-10)} L{f(gx + sgn*9)} {f(y-34)}" style="stroke:var(--wa,#E2BE6E)" stroke-width=".7"/>')
    top = f'<path d="M0 -12 C 5 -6, 5 6, 0 12 C -5 6, -5 -6, 0 -12 Z" transform="translate({f(3+8*1.9)} -150) rotate(6)" style="fill:var(--wf,url(#g));stroke:var(--ws,#8E6220)" stroke-width=".7"/>'
    stem = '<path d="M0 30 C 2 -30, 8 -90, 18 -148" style="stroke:var(--wst,url(#gv))" stroke-width="2.6" fill="none"/>'
    return '<symbol id="wheat" overflow="visible">' + stem + "".join(grains) + top + '</symbol>'


def wheat_group():
    return ('<g transform="translate(398 742) rotate(-8)"><use href="#wheat"/></g>'
            '<g transform="translate(410 744) rotate(10)"><use href="#wheat"/></g>'
            '<g transform="translate(422 748) rotate(28)"><use href="#wheat"/></g>')


def bowl():
    body = "M-128 0 C -126 58, -88 100, 0 102 C 88 100, 126 58, 128 0 C 86 16, -86 16, -128 0 Z"
    motifs = []
    for i, x in enumerate(range(-104, 105, 26)):
        y = 44 - abs(x) * 0.05
        if i % 2 == 0:
            motifs.append(f'<g transform="translate({x} {f(y)})"><path d="M0 -15 L11 0 L0 15 L-11 0 Z" fill="none" stroke="url(#g)" stroke-width="1.6"/>'
                          '<g fill="url(#g)"><ellipse cx="0" cy="-5.5" rx="2.6" ry="4.6"/><ellipse cx="0" cy="5.5" rx="2.6" ry="4.6"/><ellipse cx="-5.5" cy="0" rx="4.6" ry="2.6"/><ellipse cx="5.5" cy="0" rx="4.6" ry="2.6"/></g>'
                          '<circle r="1.8" fill="#4A0F1F"/></g>')
        else:
            motifs.append(f'<g transform="translate({x} {f(y)})"><g fill="url(#g)"><circle r="3.6"/><circle cy="-10" r="2"/><circle cy="10" r="2"/></g></g>')
    scallops = " ".join(f"M{x} 74 a6.5 6.5 0 0 0 13 0" for x in range(-91, 91, 13))
    return f'''
  <clipPath id="bowlclip"><path d="{body}"/></clipPath>
  <g id="bowl">
    <path d="{body}" fill="url(#bowlg)"/>
    <g clip-path="url(#bowlclip)">
      <path d="M-140 20 C -80 36, 80 36, 140 20" fill="none" stroke="url(#gh)" stroke-width="2.4"/>
      <path d="M-140 26 C -80 42, 80 42, 140 26" fill="none" stroke="url(#gh)" stroke-width=".9"/>
      {"".join(motifs)}
      <path d="M-140 64 C -80 78, 80 78, 140 64" fill="none" stroke="url(#gh)" stroke-width="2"/>
      <path d="{scallops}" fill="none" stroke="url(#g)" stroke-width="1.3"/>
      <path d="M-112 10 C -108 48, -86 78, -50 92" fill="none" stroke="#FFF3CC" stroke-opacity=".25" stroke-width="4" stroke-linecap="round"/>
    </g>
    <path d="{body}" fill="none" stroke="url(#g)" stroke-width="3.2"/>
    <path d="M-44 98 L-36 118 H36 L44 98" fill="#3E0C1A" stroke="url(#g)" stroke-width="3"/>
    <ellipse cx="0" cy="120" rx="46" ry="6" fill="#3E0C1A" stroke="url(#g)" stroke-width="2.4"/>
    <ellipse cx="0" cy="0" rx="128" ry="14" fill="none" stroke="url(#gh)" stroke-width="4.4"/>
    <ellipse cx="0" cy="0" rx="121" ry="10.5" fill="none" stroke="#8E6220" stroke-width="1"/>
  </g>'''


BOWL_SIL = '''<g fill="#fff"><path d="M-130 0 C -128 60, -89 102, 0 104 C 89 102, 128 60, 130 0 C 128 -10, -128 -10, -130 0 Z"/>
<path d="M-46 96 L-38 120 H38 L46 96 Z"/><ellipse cx="0" cy="120" rx="48" ry="8"/><ellipse cx="0" cy="0" rx="130.5" ry="16.5"/></g>'''

LOTUS = '''<g fill="none" stroke="url(#g)" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round">
  <path d="M0 -30 C 11 -16, 11 4, 0 16 C -11 4, -11 -16, 0 -30 Z"/>
  <path d="M-4 14 C -19 8, -28 -6, -28 -20 C -15 -16, -6 -7, -2 5"/><path d="M4 14 C 19 8, 28 -6, 28 -20 C 15 -16, 6 -7, 2 5"/>
  <path d="M-7 16 C -26 16, -42 7, -48 -6 C -33 -6, -20 1, -11 9"/><path d="M7 16 C 26 16, 42 7, 48 -6 C 33 -6, 20 1, 11 9"/>
  <path d="M-34 19 C -12 23, 12 23, 34 19"/></g>'''


def rosettes(points):
    return "".join(f'<use href="#rosette" x="{x}" y="{y}"/>' for x, y in points)


# ---------- geometry ----------
A_L, A_R, A_SPRING, A_H, A_BASE = 160, 465, 478, 122, 792
ARCH_OUT = lobed_arch(A_L - 14, A_R + 14, A_SPRING, A_H + 12, A_BASE + 14, lobes=6)
ARCH_IN = lobed_arch(A_L, A_R, A_SPRING, A_H, A_BASE, lobes=6)
B_ARCH_OUT = lobed_arch(66, 559, 430, 185, 805, lobes=7)
B_ARCH_IN = lobed_arch(80, 545, 435, 175, 793, lobes=7)

CSS = '''
@page{size:6.25in 9.25in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#5E1427}
body{-webkit-print-color-adjust:exact;print-color-adjust:exact;font-family:"Reem Kufi",sans-serif}
.page{position:relative;width:6.25in;height:9.25in;overflow:hidden;break-after:page;background:#5E1427}
.page:last-child{break-after:auto}
svg.art{position:absolute;inset:0;width:6.25in;height:9.25in}
.logo{position:absolute;left:0;right:0;top:.6in;display:flex;justify-content:center;align-items:center;gap:.12in}
.logo .mk{height:.4in;width:auto;display:block}
.logo .bar{width:1.2pt;height:.38in;background:#E2BE6E}
.logo .hb{font:700 21pt/1 "Reem Kufi";letter-spacing:.02em;color:#EDC878}
.lant{position:absolute;top:1.62in;width:.5in}
.lant img{display:block;width:100%}
.sub{position:absolute;left:0;right:0;top:2.83in;display:flex;justify-content:center;align-items:center;gap:10pt;font:600 16pt/1 "Reem Kufi";color:#F1CF7E;letter-spacing:.04em}
.sub i{width:6.5pt;height:6.5pt;background:#E2BE6E;transform:rotate(45deg)}
.msg{position:absolute;left:1.05in;right:1.05in;top:3.3in;text-align:center}
.msg h2{font:600 22pt/1.1 "Cormorant Garamond";color:#F8E7BD}
.msg h3{margin-top:3pt;font:italic 700 27.5pt/1.1 "Cormorant Garamond";color:#F1CF7E}
.msg .swash{display:block;margin:2pt auto 0;width:2.5in;height:.16in}
.msg .orn{margin:9pt auto 0;display:flex;justify-content:center;align-items:center;gap:8pt}
.msg .orn b{width:.8in;height:.8pt;background:#E2BE6E}
.msg .orn svg{width:13pt;height:13pt}
.msg .body{margin-top:8pt;font:500 13.6pt/1.45 "Reem Kufi";color:#F8E7BD}
.plq{position:absolute;left:.92in;top:5.6in;width:4.41in;height:1.05in;text-align:center}
.plq svg{position:absolute;inset:0;width:100%;height:100%}
.plq .nm{position:relative;display:block;padding-top:.17in;font:700 26pt/1 "Cormorant Garamond";color:#2A0710}
.plq .ro{position:relative;display:block;margin-top:4pt;font:italic 700 17pt/1 "Cormorant Garamond";color:#47101E}
.ig{position:absolute;left:0;right:0;top:7.0in;display:flex;justify-content:center;align-items:center;gap:9pt;font:600 15pt/1 "Cormorant Garamond";color:#F8E7BD}
.ig b{width:.45in;height:.8pt;background:#E2BE6E}
.ig svg{width:16pt;height:16pt}
'''

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Rakkas&family=Reem+Kufi:wght@500;600;700&family=Cormorant+Garamond:ital,wght@0,600;0,700;1,700&display=block" rel="stylesheet">'


def background(pid_ogee_corner):
    return f'''<rect width="625" height="925" fill="url(#bgv)"/>
  <rect width="625" height="925" fill="url(#dia)"/>
  {zipper_band()}
  {corner_panels(pid_ogee_corner)}'''


def front():
    title = ('<text x="312.5" y="262" text-anchor="middle" font-family="Rakkas" font-size="64" fill="#1A0408" fill-opacity=".6">Challah Bake</text>'
             '<text x="312.5" y="259" text-anchor="middle" font-family="Rakkas" font-size="64" fill="url(#gv)">Challah Bake</text>')
    chains = "".join(f'<path d="M{x} 168 V 192" stroke="url(#gv)" stroke-width="1.4"/><circle cx="{x}" cy="166" r="3" fill="none" stroke="#E2BE6E" stroke-width="1.3"/>' for x in (92, 533))
    return f'''<section class="page front">
<svg class="art" viewBox="0 0 625 925" aria-hidden="true"><defs>{BASE_DEFS}
  {ogee_def("ogc", 0, 0, "#C99A3B", 1.4, 1.6)}
  {ogee_def("ogw", 7, 4, "url(#g)", 2.6, 2.4)}
  {wheat_symbol()}
  {bowl()}
  <path id="winshape" d="{ARCH_IN}"/>
  <clipPath id="winclip"><use href="#winshape"/></clipPath>
</defs>
  {background("ogc")}
  {chains}
  {title}
  <!-- arch frame: dark band between two gold lines -->
  <path d="{ARCH_OUT}" fill="#3A0B17"/>
  <path d="{ARCH_OUT}" fill="url(#ogc)" opacity=".35"/>
  <!-- CLEAR WINDOW (white here = clear film, see page 3). Gold trellis printed over it. -->
  <use href="#winshape" fill="#FFFFFF"/>
  <g clip-path="url(#winclip)"><rect x="140" y="300" width="345" height="520" fill="url(#ogw)"/></g>
  <path d="{ARCH_OUT}" fill="none" stroke="url(#g)" stroke-width="3.4"/>
  <path d="{ARCH_IN}" fill="none" stroke="url(#g)" stroke-width="3"/>
  <path d="M{CX-9} {A_SPRING-A_H-26} l9 -14 9 14 -9 14z" fill="url(#g)"/>
  {rosettes([(58, 505), (58, 590), (58, 675), (567, 505), (567, 590), (567, 675), (110, 430), (515, 430)])}
  {wheat_group()}
  <g transform="translate(312.5 730)"><use href="#bowl"/></g>
</svg>
<div class="logo"><img class="mk" src="logo-gold.png" alt="MARJCC"><div class="bar"></div><span class="hb">HEBRAICA</span></div>
<div class="lant" style="left:.67in"><img src="../../email/src/lantern.svg" alt=""></div>
<div class="lant" style="right:.67in"><img src="../../email/src/lantern.svg" alt=""></div>
<p class="sub"><i></i>Golden Threads<i></i></p>
</section>'''


def back():
    plq = ('M24 0 H417 C 417 13, 428 24, 441 24 V 81 C 428 81, 417 92, 417 105 H24 C 24 92, 13 81, 0 81 V 24 C 13 24, 24 13, 24 0 Z')
    plq_in = ('M30 7 H411 C 413 19, 422 28, 434 30 V 75 C 422 77, 413 86, 411 98 H30 C 28 86, 19 77, 7 75 V 30 C 19 28, 28 19, 30 7 Z')
    return f'''<section class="page back">
<svg class="art" viewBox="0 0 625 925" aria-hidden="true"><defs>{BASE_DEFS}
  {ogee_def("ogc2", 0, 0, "#C99A3B", 1.4, 1.6)}
</defs>
  {background("ogc2")}
  <path d="{B_ARCH_OUT}" fill="#3A0B17" fill-opacity=".55"/>
  <path d="{B_ARCH_OUT}" fill="none" stroke="url(#g)" stroke-width="3.6"/>
  <path d="{B_ARCH_IN}" fill="none" stroke="url(#g)" stroke-width="1.4"/>
  <g transform="translate(312.5 292)">{LOTUS}</g>
  {rosettes([(36, 380), (589, 380), (36, 470), (589, 470), (36, 610), (589, 610), (270, 850), (355, 850)])}
</svg>
<div class="logo"><img class="mk" src="logo-gold.png" alt="MARJCC"><div class="bar"></div><span class="hb">HEBRAICA</span></div>
<div class="msg">
  <h2>Stop running on autopilot.</h2>
  <h3>Start living with intention.</h3>
  <svg class="swash" viewBox="0 0 250 16"><path d="M10 10 C 70 2, 140 2, 240 7 C 160 6, 90 8, 40 13" fill="none" stroke="#E2BE6E" stroke-width="1.8" stroke-linecap="round"/></svg>
  <div class="orn"><b></b><svg viewBox="-9 -9 18 18"><g fill="#C99A3B"><circle cx="0" cy="-6.2" r="3.4"/><circle cx="5.9" cy="-1.9" r="3.4"/><circle cx="3.6" cy="5" r="3.4"/><circle cx="-3.6" cy="5" r="3.4"/><circle cx="-5.9" cy="-1.9" r="3.4"/><circle r="3.6"/></g><circle r="2.1" fill="#4A0F1F"/></svg><b></b></div>
  <p class="body">Learn to manage stress, understand yourself better, make confident decisions, and create lasting change.</p>
</div>
<div class="plq"><svg viewBox="-3 -3 447 111"><defs>{GOLD_DEFS.split('<radialGradient')[0]}</defs>
  <path d="{plq}" fill="url(#gh)" stroke="#C99A3B" stroke-width="2.2"/>
  <path d="{plq_in}" fill="none" stroke="#47101E" stroke-width="1.2" stroke-opacity=".7"/>
  <path d="M22 52.5 l6 -6 6 6 -6 6z M407 52.5 l6 -6 6 6 -6 6z" fill="#47101E"/></svg>
  <span class="nm">Deborah Rotter</span><span class="ro">Life &amp; Success Coach</span></div>
<div class="ig"><b></b><svg viewBox="0 0 24 24" fill="none" stroke="#E2BE6E" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r="1.1" fill="#E2BE6E" stroke="none"/></svg>ig: @Deborah.Rotter<b></b></div>
</section>'''


def mask():
    return f'''<section class="page mask" style="background:#fff">
<svg class="art" viewBox="0 0 625 925" aria-hidden="true"><defs>
  {ogee_def("ogm", 7, 4, "#fff", 2.6, 2.4)}
  {wheat_symbol()}
  <path id="winshape2" d="{ARCH_IN}"/><clipPath id="winclip2"><use href="#winshape2"/></clipPath>
</defs>
  <rect width="625" height="925" fill="#fff"/>
  <rect x="12.5" y="12.5" width="600" height="900" fill="none" stroke="#00AEEF" stroke-width="1" stroke-dasharray="6 4"/>
  <use href="#winshape2" fill="#000"/>
  <g clip-path="url(#winclip2)">
    <rect x="140" y="300" width="345" height="520" fill="url(#ogm)"/>
    <g style="--wf:#fff;--ws:#fff;--wa:#fff;--wst:#fff">{wheat_group()}</g>
    <g transform="translate(312.5 730)">{BOWL_SIL}</g>
    <path d="{ARCH_IN}" fill="none" stroke="#fff" stroke-width="3"/>
  </g>
  <text x="312.5" y="90" text-anchor="middle" font-family="Reem Kufi" font-weight="700" font-size="18" fill="#000">TRANSPARENT WINDOW</text>
  <text x="312.5" y="114" text-anchor="middle" font-family="Reem Kufi" font-size="12" fill="#333">Black = clear film: no ink and no white underlay. White inside the arch = printed (gold trellis, wheat, bowl).</text>
  <text x="312.5" y="132" text-anchor="middle" font-family="Reem Kufi" font-size="12" fill="#333">Same position and size as page 1 (front). Blue dashed line = trim.</text>
</svg>
</section>'''


html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Ingredient bag</title>
{FONTS}
<style>{CSS}</style></head><body>
{front()}
{back()}
{mask()}
</body></html>'''

open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bag.html'), 'w').write(html)
print('ok')

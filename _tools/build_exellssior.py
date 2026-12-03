#!/usr/bin/env python3
"""Genera la copia brandeada para Exellssior en /exellssior/ a partir de index.html y app.js (la original no se toca).
Uso: python3 _tools/build_exellssior.py"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
A = 'exellssior/assets/'

def rep(text, pairs, name):
    for a, b in pairs:
        if a not in text: sys.exit(f'[{name}] no encontrado: {a[:80]}')
        text = text.replace(a, b)
    return text

html = (ROOT / 'index.html').read_text()
html = rep(html, [
    ('<head>', '<head>\n<base href="../">\n<meta name="robots" content="noindex">'),
    ('<title>¡appa! Media Kit</title>', '<title>Exellssior × ¡appa! · Propuesta</title>'),
    ('<meta property="og:title" content="¡appa! Media Kit">', '<meta property="og:title" content="Exellssior × ¡appa! · Propuesta">'),
    ('content="https://appa-mediakit.github.io/"', 'content="https://appa-mediakit.github.io/exellssior/"'),
    ('</head>', '<link rel="stylesheet" href="exellssior/exl.css?v=9">\n</head>'),
    ('<section class="hero" id="inicio">\n  <div class="hero-bg" aria-hidden="true"></div>', '<section class="hero hero-exl" id="inicio">\n  <div class="hero-bg" aria-hidden="true"></div>\n  <div class="exl-reflect" aria-hidden="true"></div><div class="exl-shine" aria-hidden="true"></div>'),
    ('      <span class="pill pill-green">Media Kit · ¡appa! ADS</span>\n      <h1>MÁS QUE ADS:<br><span class="light">todo el ecosistema</span> <img class="inline-logo" src="assets/img/logo-appa-white.png" alt="¡appa!"></h1>\n      <p class="hero-lead"><strong>No es solo visibilidad.</strong> Te ayudamos a <b>vender</b>, <b>fidelizar</b>, <b>regalar</b> y <b>conocer</b> a tus clientes, justo cuando están en el shopping.</p>',
     f'''      <div class="exl-lock"><img src="{A}logo-exellssior.png" alt="Exellssior" class="exl-logo"><span class="exl-x">×</span><img src="assets/img/logo-appa-white.png" alt="¡appa!" class="exl-appa"></div>
      <span class="pill pill-green">Propuesta para Exellssior · Car Detailing Premium</span>
      <h1 class="exl-h1">Dejá tu auto<br><span class="light">en buenas manos,</span><br><span class="g">mientras disfrutás.</span></h1>
      <p class="hero-lead">Llevá <strong>Exellssior</strong> a quienes ya están en el shopping: conductores de <b>17 shoppings</b> que estacionan, recorren y compran con ¡appa!, justo cuando su auto está esperando.</p>'''),
    ('>Mirá cómo se ve tu marca</a>', '>Mirá Exellssior en ¡appa!</a>'),
    ('<span>Media Kit ¡appa! ADS · Dale la vuelta al shopping</span>', '<span>Exellssior × ¡appa! · Propuesta de comunicación</span>'),
    ('<h2>Destacá tu marca<br><span class="light">dentro de los shoppings</span></h2>', '<h2>Exellssior,<br><span class="light">en cada shopping con ¡appa!</span></h2>'),
], 'index.html')
html = re.sub(r'href="#([\w-]+)"', r'href="exellssior/#\1"', html)
html = html.replace('<textPath href="exellssior/#circ">', '<textPath href="#circ">')
html = re.sub(r'src="app\.js(\?v=\d+)?"', lambda m: f'src="exellssior/app.js{m.group(1) or ""}"', html)

js = (ROOT / 'app.js').read_text()
js = rep(js, [
    ("demo: 'assets/creas/newera.jpg', brand: 'New Era'", f"demo: '{A}exl-home.jpg', brand: 'Exellssior'"),
    ("demo: 'assets/creas/lidherma-tp.jpg', brand: 'Lidherma'", f"demo: '{A}exl-touchpoint.jpg', brand: 'Exellssior'"),
], 'app.js')
js = js.replace("Campaña real · ${esc(f.brand)}", "${f.brand === 'Exellssior' ? 'Propuesta · Exellssior' : `Campaña real · ${esc(f.brand)}`}")
(ROOT / 'exellssior' / 'index.html').write_text(html)
(ROOT / 'exellssior' / 'app.js').write_text(js)
print('OK: exellssior/ generado')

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
    ('</head>', '<link rel="stylesheet" href="exellssior/exl.css?v=10">\n</head>'),
    ('<section class="hero" id="inicio">\n  <div class="hero-bg" aria-hidden="true"></div>', '<section class="hero hero-exl" id="inicio">\n  <div class="hero-bg" aria-hidden="true"></div>\n  <div class="exl-reflect" aria-hidden="true"></div><div class="exl-shine" aria-hidden="true"></div>'),
    ('      <span class="pill pill-green">Media Kit · ¡appa! ADS</span>\n      <h1>MÁS QUE ADS:<br><span class="light">todo el ecosistema</span> <img class="inline-logo" src="assets/img/logo-appa-white.png" alt="¡appa!"></h1>\n      <p class="hero-lead"><strong>No es solo visibilidad.</strong> Te ayudamos a <b>vender</b>, <b>fidelizar</b>, <b>regalar</b> y <b>conocer</b> a tus clientes, justo cuando están en el shopping.</p>',
     f'''      <div class="exl-lock"><img src="{A}logo-exellssior.png" alt="Exellssior" class="exl-logo"><span class="exl-x">×</span><img src="assets/img/logo-appa-white.png" alt="¡appa!" class="exl-appa"></div>
      <span class="pill pill-green">Propuesta para Exellssior · Car Detailing Premium</span>
      <h1 class="exl-h1">Dejá tu auto<br><span class="light">en buenas manos,</span><br><span class="g">mientras disfrutás.</span></h1>
      <p class="hero-lead">Llevá <strong>Exellssior</strong> a quienes ya están en el shopping: conductores de <b>17 shoppings</b> que estacionan, recorren y compran con ¡appa!, justo cuando su auto está esperando.</p>'''),
    ('<p class="panel-p">Cada celular muestra una campaña real que ya corrió en ¡appa!</p>', '<p class="panel-p">Cada celular muestra cómo se vería Exellssior en ¡appa!</p>'),
    ('<h2>Marcas que ya se destacan <span class="g">en ¡appa!</span></h2>', '<h2>Así se vería Exellssior <span class="g">en ¡appa!</span></h2>'),
    ('<p>Campañas reales de marcas líderes, dentro y fuera de la app: banners, pop-ups, notificaciones y mailing.</p>', '<p>Cada formato con una pieza pensada para Exellssior, dentro y fuera de la app. Arrancamos por el Touch Point: la pieza ideal para quien deja su auto en el shopping.</p>'),
    ('<p>Recorré cada formato con campañas reales de marcas que ya están en ¡appa! y subí tu pieza para ver cómo se vería la tuya: en la app, en la notificación y en el mail.</p>', '<p>Recorré cada formato con piezas de Exellssior y subí cualquier pieza propia para ver cómo se vería: en la app, en la notificación y en el mail.</p>'),
    ('>Mirá cómo se ve tu marca</a>', '>Mirá Exellssior en ¡appa!</a>'),
    ('<span>Media Kit ¡appa! ADS · Dale la vuelta al shopping</span>', '<span>Exellssior × ¡appa! · Propuesta de comunicación</span>'),
    ('<h2>Destacá tu marca<br><span class="light">dentro de los shoppings</span></h2>', '<h2>Exellssior,<br><span class="light">en cada shopping con ¡appa!</span></h2>'),
], 'index.html')
html = re.sub(r'href="#([\w-]+)"', r'href="exellssior/#\1"', html)
html = html.replace('<textPath href="exellssior/#circ">', '<textPath href="#circ">')
import time
STAMP = time.strftime('%Y%m%d%H%M%S')
html = re.sub(r'src="app\.js(\?v=\d+)?"', f'src="exellssior/app.js?v={STAMP}"', html)
html = re.sub(r'exellssior/exl\.css\?v=\d+', f'exellssior/exl.css?v={STAMP}', html)

js = (ROOT / 'app.js').read_text()
js = rep(js, [
    ("demo: 'assets/creas/levis-popup.jpg', brand: \"Levi's\"", f"demo: '{A}exl-popup.jpg', brand: 'Exellssior'"),
    ("demo: 'assets/creas/newera.jpg', brand: 'New Era'", f"demo: '{A}exl-home1.jpg', brand: 'Exellssior'"),
    ("demo: 'assets/creas/nueva-funcion.jpg', brand: '¡appa!', fit: 'contain'", f"demo: '{A}exl-home2.jpg', brand: 'Exellssior'"),
    ("demo: 'assets/creas/musica.jpg', brand: 'Abasto Shopping'", f"demo: '{A}exl-mall.jpg', brand: 'Exellssior'"),
    ("demo: 'assets/creas/byd.jpg', brand: 'BYD'", f"demo: '{A}exl-benef.jpg', brand: 'Exellssior'"),
    ("demo: 'assets/creas/xterra.jpg', brand: 'Xterra'", f"demo: '{A}exl-desc.jpg', brand: 'Exellssior'"),
    ("demo: 'assets/creas/lidherma-tp.jpg', brand: 'Lidherma'", f"demo: '{A}exl-parking.jpg', brand: 'Exellssior'"),
    ("demo: 'assets/creas/lidherma.jpg', brand: 'Lidherma',", f"demo: '{A}exl-mail.jpg', brand: 'Exellssior',"),
    ("    t: '¿Te tiro un tip?',\n    b: 'Super Miércoles Santander 🥳 Corré a tu shopping y aprovechá hasta 35% de ahorro.'",
     "    t: 'Tu auto, como nuevo ✨',\n    b: 'Car detailing premium en tu shopping. Dejalo en buenas manos mientras disfrutás.'"),
    ('<h6 class="mx-subj">Especial San Valentín 💚</h6>', '<h6 class="mx-subj">Tu auto merece brillo de showroom ✨</h6>'),
    ("'<span class=\"ex-tag\">Notificación real de ¡appa!</span>'", "'<span class=\"ex-tag\">Propuesta · Exellssior</span>'"),
    ("`Campaña real · ${esc(f.brand)}`", "'Propuesta · Exellssior'"),
    # vitrina: Touch Point primero y destacado como «la pieza para vos»
    ("      ['home1', 'Banner Home Principal', 'in'], ['home2', 'Banner Home Secundario', 'in'], ['mall', 'Banner Perfil Shopping', 'in'],\n      ['benef', 'Sección Beneficios', 'in'], ['desc', 'Sección Descuentos', 'in'], ['parking', 'Touch Point Parking', 'in'],",
     "      ['parking', 'Touch Point Parking', 'in'], ['home1', 'Banner Home Principal', 'in'], ['home2', 'Banner Home Secundario', 'in'], ['mall', 'Banner Perfil Shopping', 'in'],\n      ['benef', 'Sección Beneficios', 'in'], ['desc', 'Sección Descuentos', 'in'],"),
    ('return `<article class="show-card" data-g="${g}" style="--i:${i}">', 'return `<article class="show-card${k === \'parking\' ? \' is-pick\' : \'\'}" data-g="${g}" style="--i:${i}">${k === \'parking\' ? \'<span class="pick-badge">★ La pieza para Exellssior</span>\' : \'\'}'),
], 'app.js')
(ROOT / 'exellssior' / 'index.html').write_text(html)
(ROOT / 'exellssior' / 'app.js').write_text(js)
print('OK: exellssior/ generado')

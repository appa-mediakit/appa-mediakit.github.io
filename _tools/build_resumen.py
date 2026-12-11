#!/usr/bin/env python3
"""Genera resumen/index.html (versión corta: solo Media Kit) a partir de index.html.
Incluye: portada con celular (sin mapa), misión, números, recorrido, formatos + métricas, segmentación, simulador, medidas y cierre.
Excluye: mapa, ecosistema, GIFT y encuestas. Uso: python3 _tools/build_resumen.py"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
idx = (ROOT / 'index.html').read_text()
old = (ROOT / 'resumen' / 'index.html').read_text()
def blk(a, b):
    i = idx.index(a); return idx[i:idx.index(b, i)].rstrip() + '\n\n'
head = idx[:idx.index('<body')]
head = head.replace('<head>', '<head>\n<base href="../">', 1)
head = head.replace('<title>¡appa! Media Kit</title>', '<title>¡appa! ADS · Media Kit</title>')
head = head.replace('content="https://appa-mediakit.github.io/"', 'content="https://appa-mediakit.github.io/resumen/"')
nav = '''<header class="nav" id="nav">
  <div class="cn">
    <a href="#inicio" class="cn-logo" aria-label="¡appa! inicio"><img src="assets/img/logo-appa-white.png" alt="¡appa!"></a>
    <i class="cn-line"></i>
    <nav class="cn-pills" aria-label="Secciones">
      <a href="#mision" data-sec="mision">Misión</a>
      <a href="#recorrido" data-sec="recorrido">El recorrido</a>
      <a href="#formatos" data-sec="formatos">Formatos</a>
      <a href="#simulador" data-sec="simulador">Simulador</a>
      <a href="#medidas" data-sec="medidas">Medidas</a>
    </nav>
    <i class="cn-line cn-line-2"></i>
    <a href="#simulador" class="cn-cta">Probá tu marca</a>
  </div>
</header>

'''
hero = blk('<!-- 1 · PORTADA', '<!-- 2 · MISIÓN')
hero = re.sub(r'<div class="xh-map">.*?</div>', '<div class="xh-phone"><div class="jr-ring"></div><div class="phone phone-hero" id="heroPhone"></div></div>', hero, flags=re.S)
hero = hero.replace('<a href="#recorrido" class="xh-btn">Ver el recorrido</a>', '<a href="#formatos" class="xh-btn">Ver formatos</a>')
parts = [blk('<!-- 2 · MISIÓN', '<!-- 3 · NÚMEROS'), blk('<!-- 3 · NÚMEROS', '<!-- 4 · EL RECORRIDO'),
         blk('<!-- 4 · EL RECORRIDO', '<!-- 5 · ECOSISTEMA'), blk('<!-- 6 · FORMATOS', '<!-- 7 · SEGMENTACIÓN'),
         blk('<!-- 7 · SEGMENTACIÓN', '<!-- 9 · SIMULADOR'), blk('<!-- 9 · SIMULADOR', '<!-- 10 · MEDIDAS'),
         blk('<!-- 10 · MEDIDAS', '<!-- 11 · GIFT')]
# en la corta, la etiqueta de GIFT del recorrido queda como un formato más (sin la sección GIFT)
parts[2] = parts[2].replace('<span class="g-or">¡appa! GIFT</span>', '<span>Descuentos ¡appa!</span>')
end = old[old.index('<!-- CIERRE -->'):old.index('<div class="toast"')]
scripts = re.search(r'<script src="app\.js[^<]*</script>\n<script src="x\.js[^<]*</script>', idx).group(0)
body = ('<body class="v2 short">\n\n<div class="stars" aria-hidden="true"></div>\n\n' + nav + hero + ''.join(parts) + end +
        '<div class="toast" id="toast" role="status" aria-live="polite"></div>\n' + scripts + '\n</body>\n</html>\n')
page = head + body
page = re.sub(r'href="#([\w-]+)"', r'href="resumen/#\1"', page).replace('<textPath href="resumen/#circ">', '<textPath href="#circ">')
(ROOT / 'resumen' / 'index.html').write_text(page)
print('OK: resumen/index.html')

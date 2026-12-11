#!/usr/bin/env python3
"""Genera agencias/index.html (¡appa! ADS para agencias) con la estética del Media Kit.
Toma de index.html las secciones compartidas (logos, recorrido, formatos, simulador, medidas).
Uso: python3 _tools/build_agencias.py"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
idx = (ROOT / 'index.html').read_text()
def blk(a, b):
    i = idx.index(a); return idx[i:idx.index(b, i)].rstrip() + '\n\n'
MAIL = 'mailto:msemino@weareappa.com?subject=Propuesta%20%C2%A1appa!%20ADS%20para%20mi%20cliente&body=Marca%3A%0AObjetivo%3A%0AFechas%3A%0A'
head = idx[:idx.index('<body')]
head = head.replace('<head>', '<head>\n<base href="../">', 1)
head = head.replace('<title>¡appa! Media Kit</title>', '<title>¡appa! ADS para agencias</title>')
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Media Kit ¡appa! ADS para agencias: formatos, audiencias sobre dato real de compra y métricas para sumar ¡appa! al plan de tus clientes.">', head)
head = head.replace('<meta property="og:title" content="¡appa! Media Kit">', '<meta property="og:title" content="¡appa! ADS para agencias">')
head = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Sumá a los planes de tus clientes la app que usan las personas de 17 shoppings en cada visita.">', head)
head = head.replace('content="https://appa-mediakit.github.io/"', 'content="https://appa-mediakit.github.io/agencias/"')
band = re.search(r'<div class="xh-band">.*?</div></div>\n', idx, re.S).group(0)

nav = f'''<header class="nav" id="nav">
  <div class="cn">
    <a href="#inicio" class="cn-logo" aria-label="¡appa! inicio"><img src="assets/img/logo-appa-white.png" alt="¡appa!"></a>
    <i class="cn-line"></i>
    <nav class="cn-pills" aria-label="Secciones">
      <a href="#por-que" data-sec="por-que">Por qué ¡appa!</a>
      <a href="#audiencias" data-sec="audiencias">Audiencias</a>
      <a href="#formatos" data-sec="formatos">Formatos</a>
      <a href="#simulador" data-sec="simulador">Simulador</a>
      <a href="#medidas" data-sec="medidas">Medidas</a>
    </nav>
    <i class="cn-line cn-line-2"></i>
    <a href="#propuesta" class="cn-cta">Armemos la propuesta</a>
  </div>
</header>

'''
hero = f'''<!-- PORTADA -->
<section class="x-hero" id="inicio">
  <div class="x-glow" aria-hidden="true"></div>
  <div class="xh-in">
    <div class="xh-copy">
      <p class="x-kicker"><span class="dot"></span> Media Kit 2026 · Agencias</p>
      <h1 class="xh-title"><span class="xh-l1">¡appa! ADS</span> <span class="xh-l2">para</span> <span class="x-cap xh-cap">agencias</span></h1>
      <p class="xh-sub">Sumá a los planes de tus clientes la app que usan las personas de <b>17 shoppings</b> en cada visita, con audiencias armadas sobre <b>dato real de compra</b>.</p>
      <div class="xh-ctas"><a href="#propuesta" class="xh-btn">Armemos la propuesta</a><a href="#formatos" class="xh-btn xh-ghost">Formatos y métricas</a></div>
    </div>
    <div class="xh-phone"><div class="jr-ring"></div><div class="phone phone-hero" id="heroPhone"></div>
      <div class="float-chip chip-a"><b>68.100</b> vistas mensuales por banner</div>
      <div class="float-chip chip-b"><b>12%</b> de CTR en Pop-up</div></div>
  </div>
  {band}</section>

'''
que = '''<!-- QUÉ ES ¡APPA! -->
<section class="x-mision" id="que-es">
  <h2 class="x-reveal" data-reveal><img class="x-inline-logo" src="assets/img/logo-appa-white.png" alt="¡appa!"> llega a tus clientes en el momento de <span class="x-cap">mayor intención de compra</span></h2>
  <p class="x-sub">Las personas usan ¡appa! para encontrar descuentos y beneficios, pagar el estacionamiento, cargar sus compras y sumar puntos. Cuando lo hacen, ya están yendo al shopping o están adentro.</p>
</section>
<section class="x-nums" id="numeros">
  <div class="x-num"><b data-to="4.5" data-dec="1" data-suf="M">0</b><span>usuarios en base</span></div>
  <div class="x-num x-num-r"><b data-to="2" data-pre="+" data-suf="M">0</b><span>usuarios activos</span></div>
  <div class="x-num"><b data-to="1300" data-pre="+" data-sep="1">0</b><span>marcas presentes</span></div>
</section>

'''
porque = '''<!-- POR QUÉ SUMAR ¡APPA! AL PLAN -->
<section class="ag-why" id="por-que">
  <header class="x-head">
    <p class="x-eyebrow">Para agencias</p>
    <h2>Por qué sumar ¡appa! <span class="x-cap">a tu plan</span></h2>
    <p>Un medio que complementa la estrategia de tus clientes con presencia en el lugar donde se decide la compra.</p>
  </header>
  <div class="ag-cards">
    <div class="ag-card"><small>01</small><b>Dato real de compra</b><p>Audiencias armadas con dato propio de los shoppings: dónde compran, qué categorías eligen y cuándo.</p></div>
    <div class="ag-card"><small>02</small><b>El universo, antes de cerrar</b><p>Te pasamos el tamaño de la audiencia antes de cerrar la propuesta, para que la presentes con números.</p></div>
    <div class="ag-card"><small>03</small><b>Todo el recorrido</b><p>9 formatos dentro y fuera de la app: del primer impacto al volver a casa.</p></div>
    <div class="ag-card"><small>04</small><b>Métricas por formato</b><p>CTR, vistas, impresiones, entrega y CTOR para defender el plan con tu cliente.</p></div>
  </div>
</section>

'''
donde = '''<!-- DÓNDE ESTAMOS -->
<section class="ag-where" id="donde">
  <div class="ag-map"><canvas id="mapCanvas" width="700" height="1100" aria-label="Mapa de Argentina con los shoppings de ¡appa!"></canvas></div>
  <div>
    <p class="x-eyebrow">Dónde estamos</p>
    <h2 class="x-giant"><b data-to="17">0</b> <span>shoppings</span></h2>
    <div class="ag-regions">
      <div><h3>AMBA <small>Ciudad y Gran Buenos Aires</small></h3><ul><li>Alto Palermo</li><li>Abasto Shopping</li><li>Patio Bullrich</li><li>Alcorta Shopping</li><li>DOT Baires</li><li>Alto Avellaneda</li><li>Palermo OFF</li><li>Distrito Arcos</li><li>Soleil Premium Outlet</li><li>Terrazas de Mayo</li></ul></div>
      <div><h3>Interior <small>Santa Fe, Córdoba, Mendoza, Salta y Neuquén</small></h3><ul><li>Alto Rosario</li><li>Ribera Shopping</li><li>Córdoba Shopping</li><li>Mendoza Shopping</li><li>Alto NOA</li><li>Alto Comahue</li></ul></div>
    </div>
  </div>
</section>

'''
aud = '''<!-- AUDIENCIAS -->
<section class="x-seg" id="audiencias">
  <header class="x-head">
    <p class="x-eyebrow">Audiencias</p>
    <h2>Un target <span class="x-cap">para cada plan</span></h2>
    <p>Armamos la audiencia con dato propio de los shoppings y te pasamos el universo antes de cerrar la propuesta.</p>
  </header>
  <div class="ag-crit">
    <div><b>Shopping o región</b><span>AMBA, interior o un shopping puntual.</span></div>
    <div><b>Perfil</b><span>Género y rango de edad.</span></div>
    <div><b>Categorías de consumo</b><span>Por ejemplo, moda.</span></div>
    <div><b>Compras recientes</b><span>Por ejemplo, quienes compraron en DOT en los últimos 3 meses.</span></div>
  </div>
  <div class="xs-funnel funnel" id="funnel">
    <p class="xs-t">Ejemplo: de la base total a un shopping y una categoría</p>
    <div class="fn" style="--w:100%"><span>Usuarios</span><b>450K</b></div>
    <div class="fn" style="--w:78%"><span>Mujeres</span><b>215K</b></div>
    <div class="fn" style="--w:58%"><span>18 a 50 años</span><b>100K</b></div>
    <div class="fn" style="--w:40%"><span>Alto Palermo</span><b>38K</b></div>
    <div class="fn fn-last" style="--w:26%"><span>Interés en moda</span><b>16K</b></div>
  </div>
</section>

'''
partner = f'''<!-- CÓMO TRABAJAMOS -->
<section class="ag-how" id="como">
  <header class="x-head">
    <p class="x-eyebrow">Cómo trabajamos juntos</p>
    <h2>De la idea <span class="x-cap">al plan</span></h2>
  </header>
  <ol class="ag-steps">
    <li><span>1</span><b>Nos contás</b><p>La marca, el objetivo y las fechas de tu cliente.</p></li>
    <li><span>2</span><b>Armamos la audiencia</b><p>Te pasamos el universo con dato real de los shoppings.</p></li>
    <li><span>3</span><b>Te enviamos el plan</b><p>Formatos recomendados y valores, listos para presentar.</p></li>
    <li><span>4</span><b>Salimos al aire</b><p>Con las medidas de cada pieza y las métricas por formato.</p></li>
  </ol>
</section>

'''
end = f'''<!-- PROPUESTA / CONTACTO -->
<section class="x-end" id="propuesta">
  <h2 class="x-end-big">Armemos la propuesta<br>para tu cliente<span>!</span></h2>
  <div class="x-end-row">
    <p>Contanos la marca, el objetivo y las fechas, y te pasamos el universo de audiencia y un plan con valores. También buscamos agencias para trabajar como partners.</p>
    <div class="ag-contact">
      <div><b>Lucía Semino</b><span>Alianzas y Nuevos Negocios, ¡appa!</span></div>
      <a class="ag-mail" href="{MAIL}">msemino@weareappa.com <i>→</i></a>
    </div>
  </div>
  <div class="x-end-foot"><img src="assets/img/logo-appa-mono-dark.png" alt="¡appa!"><span>Media Kit ¡appa! ADS para agencias · Dale la vuelta al shopping</span></div>
</section>

'''
parts = [blk('<!-- 4 · EL RECORRIDO', '<!-- 5 · ECOSISTEMA'), blk('<!-- 6 · FORMATOS', '<!-- 7 · SEGMENTACIÓN'),
         blk('<!-- 9 · SIMULADOR', '<!-- 10 · MEDIDAS'), blk('<!-- 10 · MEDIDAS', '<!-- 11 · GIFT')]
parts[0] = parts[0].replace('<span class="g-or">¡appa! GIFT</span>', '<span>Descuentos ¡appa!</span>')
parts[1] = parts[1].replace('<h2>Marcas que ya <span class="x-cap">se destacan</span></h2>', '<h2>Formas <span class="x-cap">de destacar</span> a tu cliente</h2>')
scripts = re.search(r'<script src="app\.js[^<]*</script>\n<script src="x\.js[^<]*</script>', idx).group(0)
body = ('<body class="v2 ag">\n\n<div class="stars" aria-hidden="true"></div>\n\n' + nav + hero + que + porque + donde + aud +
        parts[0] + parts[1] + parts[2] + parts[3] + partner + end +
        '<div class="toast" id="toast" role="status" aria-live="polite"></div>\n' + scripts + '\n</body>\n</html>\n')
page = head + body
page = re.sub(r'href="#([\w-]+)"', r'href="agencias/#\1"', page).replace('<textPath href="agencias/#circ">', '<textPath href="#circ">')
(ROOT / 'agencias' / 'index.html').write_text(page)
print('OK: agencias/index.html')

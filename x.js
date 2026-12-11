/* ¡appa! Media Kit · interacciones editoriales (corre después de app.js) */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- 1. Misión: revelado palabra por palabra según el scroll (sin frenar el scroll)
  const rv = $('[data-reveal]');
  if (rv) {
    const walk = node => [...node.childNodes].forEach(n => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(t => {
          if (!t.trim()) { frag.append(t); return; }
          const s = document.createElement('span'); s.className = 'w'; s.textContent = t; frag.append(s);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1 && n.tagName !== 'IMG') walk(n);
      else if (n.nodeType === 1) n.classList.add('w');
    });
    walk(rv);
  }
  const words = $$('.x-reveal .w');

  // ---- 2. Números que cuentan
  const fmt = (el, v) => {
    const dec = +el.dataset.dec || 0, pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    return pre + (el.dataset.sep ? Math.round(v).toLocaleString('es-AR') : v.toFixed(dec)) + suf;
  };
  const count = el => {
    const end = parseFloat(el.dataset.to), t0 = performance.now(), d = 1600;
    const st = t => { const p = Math.min(1, (t - t0) / d), e = 1 - (1 - p) ** 4; el.textContent = fmt(el, end * e); if (p < 1) requestAnimationFrame(st); };
    reduce ? (el.textContent = fmt(el, end)) : requestAnimationFrame(st);
  };
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { count(e.target); io.unobserve(e.target); } }), { threshold: .5 });
  $$('[data-to]').forEach(el => io.observe(el));

  // ---- 3. Recorrido: el celular fijo cambia de pantalla según el paso activo
  const ORDER = ['home1', 'home2', 'mall', 'benef', 'desc', 'parking', 'popup', 'push', 'mail']; // orden de la vitrina de app.js
  const cards = $$('#showRail .show-card');
  const phoneOf = k => { const c = cards[ORDER.indexOf(k)]; return c ? c.querySelector('.phone').outerHTML : ''; };
  const stage = $('.jr-phone');
  const steps = $$('.jr-step');
  steps.forEach(s => { const m = s.querySelector('.jr-mph'); if (m) m.innerHTML = phoneOf(s.dataset.k); });
  let cur = '';
  const show = k => {
    if (!stage || k === cur) return; cur = k;
    stage.classList.add('swap');
    setTimeout(() => { stage.innerHTML = phoneOf(k); stage.classList.remove('swap'); }, 220);
  };
  const so = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    steps.forEach(s => s.classList.toggle('on', s === e.target));
    show(e.target.dataset.k);
  }), { rootMargin: '-45% 0px -45% 0px' });
  steps.forEach(s => so.observe(s));
  if (steps[0]) { steps[0].classList.add('on'); show(steps[0].dataset.k); }

  // ---- 4. Nav: la cápsula de la sección visible se ilumina
  const pills = $$('.cn-pills a');
  const secs = pills.map(a => document.getElementById(a.dataset.sec)).filter(Boolean);
  const no = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) pills.forEach(a => a.classList.toggle('on', a.dataset.sec === e.target.id));
  }), { rootMargin: '-40% 0px -55% 0px' });
  secs.forEach(s => no.observe(s));

  // ---- 5. Ecosistema 3D: el prisma gira con el scroll (y un poco solo)
  const eco = $('#eco3d');
  let spin = 0;
  const tick = () => {
    if (eco) {
      const r = eco.getBoundingClientRect(), vh = innerHeight;
      const p = (vh - r.top) / (vh + r.height); // 0 → 1 mientras cruza la pantalla
      spin += reduce ? 0 : .08;
      eco.style.transform = `rotateX(-8deg) rotateY(${(-p * 360 + spin).toFixed(2)}deg)`;
    }
    // revelado de la misión
    if (words.length) {
      const r = rv.getBoundingClientRect(), vh = innerHeight;
      const p = Math.min(1, Math.max(0, (vh * .85 - r.top) / (r.height + vh * .35)));
      const n = Math.round(p * words.length);
      words.forEach((w, i) => w.classList.toggle('on', i < n || reduce));
    }
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);

  // ---- 6. Mapa de puntos de Argentina con los shoppings
  const cv = $('#mapCanvas');
  if (cv) {
    const ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    // contorno simplificado (lon, lat)
    const AR = [[-65.7,-22.1],[-64.3,-22.8],[-62.8,-22.0],[-61.0,-23.4],[-59.0,-24.3],[-57.6,-25.3],[-54.6,-25.6],[-53.7,-26.2],[-54.2,-27.3],[-55.7,-28.2],[-56.4,-28.9],[-57.6,-30.2],[-57.9,-31.4],[-58.2,-33.1],[-58.5,-34.3],[-57.2,-35.4],[-56.7,-36.4],[-57.6,-38.2],[-59.6,-38.7],[-62.2,-38.8],[-62.4,-40.4],[-63.8,-41.1],[-65.1,-40.8],[-65.1,-41.9],[-63.6,-42.6],[-64.9,-43.1],[-65.3,-44.6],[-66.6,-45.1],[-67.5,-46.1],[-66.3,-47.4],[-65.9,-48.0],[-67.6,-49.0],[-68.9,-50.3],[-69.1,-51.6],[-68.4,-52.3],[-71.4,-52.0],[-72.3,-51.0],[-73.2,-50.0],[-72.6,-48.3],[-71.9,-46.8],[-71.7,-44.6],[-71.9,-43.4],[-71.7,-41.6],[-71.9,-40.1],[-71.1,-37.6],[-70.5,-35.9],[-70.0,-33.4],[-70.4,-31.2],[-69.5,-29.0],[-68.4,-27.0],[-68.6,-25.0],[-67.3,-23.6],[-66.9,-22.4]];
    const TF = [[-68.6,-52.6],[-68.6,-54.9],[-66.5,-55.0],[-65.2,-54.8],[-66.9,-53.8]];
    const lon0 = -75, lon1 = -49.5, lat0 = -21.5, lat1 = -55.6;
    const X = lon => (lon - lon0) / (lon1 - lon0) * W, Y = lat => (lat - lat0) / (lat1 - lat0) * H;
    const path = poly => { const p = new Path2D(); poly.forEach(([a, b], i) => i ? p.lineTo(X(a), Y(b)) : p.moveTo(X(a), Y(b))); p.closePath(); return p; };
    const P1 = path(AR), P2 = path(TF);
    const dots = [];
    for (let y = 8; y < H; y += 14) for (let x = 8; x < W; x += 14) if (ctx.isPointInPath(P1, x, y) || ctx.isPointInPath(P2, x, y)) dots.push([x, y]);
    const PINS = [[-58.40, -34.60, 'Buenos Aires', 1], [-60.65, -32.95, 'Rosario', 1], [-64.18, -31.42, 'Córdoba', 1], [-68.83, -32.89, 'Mendoza', -1], [-65.41, -24.79, 'Salta', 1], [-68.06, -38.95, 'Neuquén', 1]];
    let t0 = null, visible = false;
    new IntersectionObserver(es => { visible = es[0].isIntersecting; if (visible && !t0) t0 = performance.now(); }).observe(cv);
    const draw = t => {
      if (visible) {
        const p = Math.min(1, (t - t0) / 1800);
        ctx.clearRect(0, 0, W, H);
        dots.forEach(([x, y], i) => {
          const show = (y / H) < p * 1.15;
          ctx.fillStyle = show ? 'rgba(255,255,255,.28)' : 'rgba(255,255,255,.05)';
          ctx.beginPath(); ctx.arc(x, y, 2.2, 0, 7); ctx.fill();
        });
        PINS.forEach(([lo, la, n, side], i) => {
          const x = X(lo), y = Y(la), a = Math.max(0, Math.min(1, p * 1.6 - i * .12));
          if (!a) return;
          const pulse = (t / 1400 + i * .3) % 1;
          ctx.strokeStyle = `rgba(13,214,168,${(1 - pulse) * .7 * a})`; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.arc(x, y, 8 + pulse * 34, 0, 7); ctx.stroke();
          ctx.fillStyle = `rgba(13,214,168,${a})`; ctx.shadowColor = '#0DD6A8'; ctx.shadowBlur = 18;
          ctx.beginPath(); ctx.arc(x, y, i === 0 ? 11 : 7, 0, 7); ctx.fill(); ctx.shadowBlur = 0;
          ctx.fillStyle = `rgba(255,255,255,${a})`; ctx.font = `600 ${Math.round(Math.max(24, 12.5 * W / (cv.clientWidth || W)))}px Poppins, sans-serif`;
          const label = n.toUpperCase(), tw = ctx.measureText(label).width;
          ctx.fillText(label, side > 0 ? x + 20 : x - 20 - tw, y + (n === 'Córdoba' ? -14 : n === 'Rosario' ? 2 : 8));
        });
      }
      requestAnimationFrame(draw);
    };
    requestAnimationFrame(draw);
  }
})();

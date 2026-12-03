// Genera las piezas de Exellssior en las medidas oficiales de ¡appa! (servir el repo en :8791 y correr:
// node _tools/exl_creas.js <carpeta-salida>). Luego se pasan a JPG en exellssior/assets/.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const A = 'http://localhost:8791/exellssior/assets/';
const FONT = '<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&display=swap" rel="stylesheet">';
const CSS = `*{margin:0;box-sizing:border-box}body{font-family:Poppins,sans-serif;color:#fff;background:#000}
.c{position:relative;overflow:hidden;background:#050505}
.bg{position:absolute;background-size:cover;background-position:center;filter:grayscale(.3) contrast(1.12) brightness(.85)}
.f{position:absolute;inset:0}
.k{font-weight:600;letter-spacing:.3em;text-transform:uppercase;color:#cfd5d8}
.h{font-weight:800;line-height:1.02;letter-spacing:-.02em}.h span{font-weight:300}
.btn{display:inline-block;background:#fff;color:#0a0a0a;font-weight:700;border-radius:999px;text-transform:uppercase;letter-spacing:.06em;white-space:nowrap}
.tag{display:inline-block;background:#0DD6A8;color:#06241d;font-weight:700;border-radius:999px;text-transform:uppercase;letter-spacing:.08em}`;
const logo = h => `<img src="${A}logo-exellssior.png" style="height:${h}px;width:auto;display:block">`;
const P = {
  popup: [960, 1398, `
    <div class="bg" style="inset:0;background-image:url(${A}foam.jpg);background-position:50% 55%"></div>
    <div class="f" style="background:linear-gradient(180deg,rgba(0,0,0,.92) 0%,rgba(0,0,0,.45) 42%,rgba(0,0,0,.25) 62%,rgba(0,0,0,.95) 83%,#000 100%)"></div>
    <div style="position:absolute;left:0;right:0;top:0;height:1158px;padding:90px 80px 70px;display:flex;flex-direction:column;align-items:center;text-align:center">
      ${logo(150)}
      <div class="h" style="font-size:78px;margin-top:70px">Dejá tu auto<br><span>en buenas manos</span></div>
      <div style="font-size:34px;font-weight:300;margin-top:26px;color:#e8ecee">Car detailing premium<br>mientras disfrutás del shopping.</div>
      <div class="k" style="font-size:24px;margin-top:auto">Limpieza · Brillo · Detalle</div>
    </div>`],
  home1: [1240, 598, `
    <div class="bg" style="right:0;top:0;bottom:0;width:62%;background-image:url(${A}foam.jpg);background-position:50% 62%"></div>
    <div class="f" style="background:linear-gradient(90deg,#050505 34%,rgba(5,5,5,.75) 50%,rgba(5,5,5,0) 75%)"></div>
    <div style="position:absolute;left:72px;top:0;bottom:0;width:640px;display:flex;flex-direction:column;justify-content:center">
      <div style="align-self:flex-start">${logo(92)}</div>
      <div class="h" style="font-size:62px;margin-top:34px">Dejá tu auto<br><span>en buenas manos</span></div>
      <div style="font-size:24px;font-weight:300;margin-top:14px;color:#e8ecee">mientras disfrutás del shopping.</div>
      <div style="display:flex;align-items:center;gap:26px;margin-top:38px"><span class="btn" style="font-size:19px;padding:16px 34px">Reservá tu lavado</span><span class="k" style="font-size:14px">Limpieza · Brillo · Detalle</span></div>
    </div>`],
  home2: [750, 174, `
    <div class="bg" style="right:0;top:0;bottom:0;width:48%;background-image:url(${A}foam.jpg);background-position:50% 60%"></div>
    <div class="f" style="background:linear-gradient(90deg,#050505 48%,rgba(5,5,5,0) 85%)"></div>
    <div style="position:absolute;inset:0;padding:0 30px;display:flex;align-items:center;gap:26px">
      ${logo(84)}
      <div><div class="h" style="font-size:24px">Dejá tu auto <span>en buenas manos</span></div><div class="k" style="font-size:12px;margin-top:8px">Car Detailing Premium</div></div>
      <span class="btn" style="font-size:14px;padding:11px 20px;margin-left:auto">Reservá</span>
    </div>`],
  mall: [686, 196, `
    <div class="bg" style="right:0;top:0;bottom:0;width:50%;background-image:url(${A}truck.jpg);background-position:50% 50%"></div>
    <div class="f" style="background:linear-gradient(90deg,#050505 46%,rgba(5,5,5,.2) 85%)"></div>
    <div style="position:absolute;inset:0;padding:0 28px;display:flex;align-items:center;gap:22px">
      ${logo(92)}
      <div><div class="h" style="font-size:27px">Dejá tu auto<br><span>en buenas manos</span></div><span class="btn" style="font-size:12px;padding:8px 16px;margin-top:12px">Conocé más</span></div>
    </div>`],
  benef: [1200, 610, `
    <div class="bg" style="inset:0;background-image:url(${A}interior.jpg);background-position:50% 40%;left:40%"></div>
    <div class="f" style="background:linear-gradient(90deg,#050505 42%,rgba(5,5,5,.6) 60%,rgba(5,5,5,0) 85%)"></div>
    <div style="position:absolute;left:70px;top:0;bottom:0;width:620px;display:flex;flex-direction:column;justify-content:center">
      <div style="align-self:flex-start">${logo(88)}</div>
      <span class="tag" style="font-size:16px;padding:9px 20px;margin-top:34px;align-self:flex-start">Beneficio exclusivo ¡appa!</span>
      <div class="h" style="font-size:58px;margin-top:22px">Dejá tu auto<br><span>en buenas manos</span></div>
      <div style="font-size:24px;font-weight:300;margin-top:14px;color:#e8ecee">mientras disfrutás del shopping.</div>
      <div style="margin-top:30px"><span class="btn" style="font-size:18px;padding:15px 32px">Ver beneficio</span></div>
    </div>`],
  desc: [1200, 610, `
    <div class="bg" style="inset:0;left:38%;background-image:url(${A}truck.jpg);background-position:50% 55%"></div>
    <div class="f" style="background:linear-gradient(90deg,#050505 40%,rgba(5,5,5,.6) 58%,rgba(5,5,5,0) 85%)"></div>
    <div style="position:absolute;left:70px;top:0;bottom:0;width:640px;display:flex;flex-direction:column;justify-content:center">
      <div style="align-self:flex-start">${logo(88)}</div>
      <div class="h" style="font-size:60px;margin-top:36px">Dejá tu auto<br><span>en buenas manos</span></div>
      <div style="font-size:24px;font-weight:300;margin-top:14px;color:#e8ecee">Car detailing premium con descuento ¡appa!</div>
      <div style="margin-top:32px"><span class="btn" style="font-size:18px;padding:15px 32px">Ver descuento</span></div>
    </div>`],
  parking: [694, 870, `
    <div class="bg" style="inset:0;background-image:url(${A}foam.jpg);background-position:50% 60%"></div>
    <div class="f" style="background:linear-gradient(180deg,rgba(0,0,0,.92) 0%,rgba(0,0,0,.55) 38%,rgba(0,0,0,.15) 62%,rgba(0,0,0,.85) 100%)"></div>
    <div style="position:absolute;inset:0;padding:58px 56px;display:flex;flex-direction:column;align-items:center;text-align:center">
      ${logo(96)}
      <div style="width:64px;height:2px;background:#fff;margin:34px 0 26px"></div>
      <div class="h" style="font-size:52px">Dejá tu auto<br><span>en buenas manos</span></div>
      <div style="font-size:22px;font-weight:300;margin-top:14px;color:#e8ecee">mientras disfrutás del shopping.</div>
      <div style="margin-top:auto"><div class="k" style="font-size:15px;margin-bottom:22px">Car Detailing Premium</div><span class="btn" style="font-size:20px;padding:18px 40px">Reservá tu lavado</span></div>
    </div>`],
  mail: [620, 733, `
    <div class="bg" style="left:0;right:0;bottom:0;height:62%;background-image:url(${A}foam.jpg);background-position:50% 60%"></div>
    <div class="f" style="background:linear-gradient(180deg,#050505 38%,rgba(5,5,5,.3) 60%,rgba(5,5,5,.85) 100%)"></div>
    <div style="position:absolute;inset:0;padding:48px 44px;display:flex;flex-direction:column;align-items:center;text-align:center">
      ${logo(92)}
      <div class="h" style="font-size:46px;margin-top:30px">Dejá tu auto<br><span>en buenas manos</span></div>
      <div style="font-size:19px;font-weight:300;margin-top:12px;color:#e8ecee">mientras disfrutás del shopping.</div>
      <div style="margin-top:auto"><span class="btn" style="font-size:17px;padding:15px 34px">Reservá tu turno</span></div>
    </div>`],
};
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ deviceScaleFactor: 1, viewport: { width: 1400, height: 1500 } });
  for (const [k, [w, h, html]] of Object.entries(P)) {
    await p.setContent(`<!doctype html><html><head>${FONT}<style>${CSS}</style></head><body><div class="c" id="x" style="width:${w}px;height:${h}px">${html}</div></body></html>`, { waitUntil: 'networkidle' });
    await p.waitForTimeout(300);
    await (await p.$('#x')).screenshot({ path: `${process.argv[2]}/exl-${k}.png` });
  }
  await b.close();
})();

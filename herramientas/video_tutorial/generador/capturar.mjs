// Saca una captura 1920x1080 por escena, con resaltado y texto, usando Edge por CDP.
// Uso: node capturar.mjs <carpeta_sitio> <carpeta_salida>
import { spawn } from 'node:child_process';
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';

const AQUI = dirname(fileURLToPath(import.meta.url));
const SITIO = process.argv[2];
const SALIDA = process.argv[3];
mkdirSync(SALIDA, { recursive: true });
const escenas = JSON.parse(readFileSync(join(AQUI, 'escenas.json'), 'utf8'));
const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const PUERTO = 9333;
const espera = ms => new Promise(r => setTimeout(r, ms));

const edge = spawn(EDGE, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run',
  `--remote-debugging-port=${PUERTO}`, `--user-data-dir=${join(AQUI, 'perfil-edge')}`, 'about:blank'], { stdio: 'ignore' });

let lista;
for (let i = 0; i < 50; i++) {
  try { lista = await (await fetch(`http://127.0.0.1:${PUERTO}/json/list`)).json(); if (lista.some(t => t.type === 'page')) break; } catch {}
  await espera(300);
}
const pagina = lista.find(t => t.type === 'page');
const ws = new WebSocket(pagina.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let n = 0; const pend = new Map(); const eventos = [];
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data);
  if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } else if (m.method) eventos.push(m.method);
});
const cdp = (method, params = {}) => new Promise((res, rej) => {
  const id = ++n; pend.set(id, m => m.error ? rej(new Error(method + ': ' + m.error.message)) : res(m.result));
  ws.send(JSON.stringify({ id, method, params }));
});
const evaluar = async expr => {
  const r = await cdp('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || 'error JS');
  return r.result.value;
};
await cdp('Page.enable'); await cdp('Runtime.enable');

// Sesión iniciada: acceso.js acepta en sessionStorage el mismo HASH que tiene guardado (no hace falta la contraseña)
const HASH = readFileSync(join(SITIO, 'acceso.js'), 'utf8').match(/var HASH = "([0-9a-f]+)"/)[1];
await cdp('Page.addScriptToEvaluateOnNewDocument', {
  source: `try{sessionStorage.setItem('acceso8vo', JSON.stringify({h:'${HASH}'}))}catch(e){}`
});

async function ir(url, ancho, alto, escala, movil) {
  await cdp('Emulation.setDeviceMetricsOverride', { width: ancho, height: alto, deviceScaleFactor: escala, mobile: movil });
  eventos.length = 0;
  await cdp('Page.navigate', { url });
  for (let i = 0; i < 100 && !eventos.includes('Page.loadEventFired'); i++) await espera(100);
  await evaluar('document.fonts.ready.then(()=>true)');
  await espera(800);
}

// Capa de resaltado y texto (se inyecta en la página)
const CAPA = String.raw`
window.__capa = function(sels, texto, paso, total, altoMax, separado){
  document.getElementById('__tour')?.remove();
  const d=document.createElement('div'); d.id='__tour';
  d.innerHTML='<style>#__tour{position:fixed;inset:0;z-index:9999;pointer-events:none;font-family:Nunito,sans-serif}'+
  '#__tour .hl{position:fixed;border:4px solid #f2b632;border-radius:16px;box-shadow:0 0 0 9999px rgba(15,18,32,.55),0 0 0 10px rgba(242,182,50,.35)}'+
  '#__tour .cap{position:fixed;left:50%;bottom:26px;transform:translateX(-50%);background:#1d2233;color:#fff;border-radius:99px;padding:14px 30px 14px 16px;display:flex;align-items:center;gap:16px;box-shadow:0 12px 30px rgba(0,0,0,.35);max-width:92vw}'+
  '#__tour .cap b{background:#f2b632;color:#1d2233;border-radius:99px;padding:4px 14px;font-weight:800;font-size:16px;white-space:nowrap}'+
  '#__tour .cap span{font-family:Fredoka,Nunito,sans-serif;font-weight:600;font-size:27px;line-height:1.2}</style>';
  const vh=innerHeight, vw=innerWidth, cajas=[];
  for(const s of sels){const el=document.querySelector(s); if(!el) throw new Error('no existe '+s); cajas.push(el.getBoundingClientRect());}
  if(cajas.length && separado){
    // un recuadro por elemento; el oscurecido es una sola capa SVG con huecos
    const p=8; let huecos='';
    for(const r of cajas){
      const x=r.left-p, y=r.top-p, w=r.width+2*p, h=r.height+2*p;
      huecos+='<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="16" fill="black"/>';
      const hl=document.createElement('div'); hl.className='hl'; hl.style.boxShadow='0 0 0 10px rgba(242,182,50,.35)';
      Object.assign(hl.style,{left:x+'px',top:y+'px',width:w+'px',height:h+'px'}); d.appendChild(hl);
    }
    d.insertAdjacentHTML('afterbegin','<svg width="'+vw+'" height="'+vh+'" style="position:fixed;inset:0"><defs><mask id="__m"><rect width="100%" height="100%" fill="white"/>'+huecos+'</mask></defs><rect width="100%" height="100%" fill="rgba(15,18,32,.55)" mask="url(#__m)"/></svg>');
  } else if(cajas.length){
    let x1=Math.min(...cajas.map(r=>r.left)), y1=Math.min(...cajas.map(r=>r.top)), x2=Math.max(...cajas.map(r=>r.right)), y2=Math.max(...cajas.map(r=>r.bottom));
    if(altoMax) y2=Math.max(y2, y1+altoMax);
    const p=10; x1=Math.max(6,x1-p); y1=Math.max(6,y1-p); x2=Math.min(vw-6,x2+p); y2=Math.min(vh-(texto?110:6),y2+p);
    const hl=document.createElement('div'); hl.className='hl'; Object.assign(hl.style,{left:x1+'px',top:y1+'px',width:(x2-x1)+'px',height:(y2-y1)+'px'}); d.appendChild(hl);
  }
  if(texto){const c=document.createElement('div'); c.className='cap'; c.innerHTML='<b>Paso '+paso+' de '+total+'</b><span></span>'; c.querySelector('span').textContent=texto; d.appendChild(c);}
  document.body.appendChild(d); return true;
};`;

const pasos = escenas.filter(e => e.tipo !== 'titulo');
for (const e of escenas) {
  const archivo = join(SALIDA, `escena_${e.id}.png`);
  if (e.tipo === 'titulo') {
    const html = join(AQUI, `titulo_${e.id}.html`);
    writeFileSync(html, `<!doctype html><html lang="es"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
<style>body{margin:0;height:100vh;display:grid;place-items:center;background:radial-gradient(circle at 85% 20%,#3b4a7a 0,#1d2233 60%);color:#fff;font-family:Nunito,sans-serif;overflow:hidden;position:relative}
.deco{position:absolute;right:-10px;top:-20px;font-size:150px;opacity:.18;letter-spacing:-20px}
.c{text-align:center;padding:0 60px}.chip{display:inline-block;background:#f2b632;color:#1d2233;font-weight:800;border-radius:99px;padding:6px 18px;font-size:18px;letter-spacing:.04em;text-transform:uppercase}
h1{font-family:Fredoka,sans-serif;font-size:78px;margin:.3em 0 .15em;line-height:1.1}p{font-size:28px;color:#d6dcf0;margin:0}
.mat{display:flex;gap:18px;justify-content:center;margin-top:44px}.mat span{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);border-radius:16px;padding:12px 22px;font-size:22px;font-weight:700}</style></head>
<body><div class="deco">${e.deco ?? '📚✏️🌎'}</div><div class="c"><span class="chip">${e.chip}</span><h1>${e.titulo}</h1><p>${e.sub}</p>
<div class="mat">${(e.etiquetas || []).map(t => `<span>${t}</span>`).join('')}</div></div></body></html>`);
    await ir(pathToFileURL(html).href, 1280, 720, 1.5, false);
  } else if (e.celular) {
    // captura del celular y luego composición dentro de un marco de teléfono
    await ir(pathToFileURL(join(SITIO, e.url)).href, 390, 844, 2, true);
    await evaluar(`document.documentElement.style.scrollBehavior='auto';true`);
    await evaluar(CAPA + `;true`);
    const r1 = await cdp('Page.captureScreenshot', { format: 'png' });
    if (e.clic) { await evaluar(`document.querySelector(${JSON.stringify(e.clic)}).click();true`); await espera(600); }
    await evaluar(`__capa(${JSON.stringify([e.resaltar])}, '', 0, 0)`);
    const r2 = await cdp('Page.captureScreenshot', { format: 'png' });
    const paso = pasos.indexOf(e) + 1;
    const comp = join(AQUI, `celular_${e.id}.html`);
    writeFileSync(comp, `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Nunito:wght@800&display=swap" rel="stylesheet">
<style>body{margin:0;height:100vh;background:radial-gradient(circle at 85% 20%,#3b4a7a 0,#1d2233 60%);display:flex;align-items:center;justify-content:center;gap:70px;font-family:Nunito,sans-serif;overflow:hidden}
.tel{height:560px;border:10px solid #0d1020;border-radius:40px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.45);background:#000}.tel img{height:100%;display:block}
.fl{color:#f2b632;font-size:70px;font-family:Fredoka}
.cap{position:fixed;left:50%;bottom:26px;transform:translateX(-50%);background:#1d2233;color:#fff;border-radius:99px;padding:14px 30px 14px 16px;display:flex;align-items:center;gap:16px;box-shadow:0 12px 30px rgba(0,0,0,.35);border:1px solid #303750}
.cap b{background:#f2b632;color:#1d2233;border-radius:99px;padding:4px 14px;font-size:16px}.cap span{font-family:Fredoka,sans-serif;font-weight:600;font-size:27px}</style></head>
<body><div class="tel"><img src="data:image/png;base64,${r1.data}"></div><div class="fl">➜</div><div class="tel"><img src="data:image/png;base64,${r2.data}"></div>
<div class="cap"><b>Paso ${paso} de ${pasos.length}</b><span>${e.texto}</span></div></body></html>`);
    await ir(pathToFileURL(comp).href, 1280, 720, 1.5, false);
  } else {
    await ir(pathToFileURL(join(SITIO, e.url)).href, 1280, 720, 1.5, false);
    await evaluar(`document.documentElement.style.scrollBehavior='auto';true`);
    if (e.ir) {
      await evaluar(`(()=>{const el=document.querySelector(${JSON.stringify(e.ir)});if(!el)throw new Error(${JSON.stringify('no existe ' + e.ir)});
        scrollTo(0, el.getBoundingClientRect().top+scrollY-${e.offset ?? 40});return true})()`);
      await espera(1500);
    }
    if (e.clic) { await evaluar(`document.querySelector(${JSON.stringify(e.clic)}).click();true`); await espera(500); }
    const sels = [].concat(e.resaltar || []);
    await evaluar(CAPA + `;__capa(${JSON.stringify(sels)}, ${JSON.stringify(e.texto)}, ${pasos.indexOf(e) + 1}, ${pasos.length}, ${e.resaltarAlto || 0}, ${!!e.separado})`);
    await espera(200);
  }
  const shot = await cdp('Page.captureScreenshot', { format: 'png' });
  writeFileSync(archivo, Buffer.from(shot.data, 'base64'));
  console.log('ok', archivo);
}
ws.close(); edge.kill();
process.exit(0);

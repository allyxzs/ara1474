"""Trilingual page for ARA 1474 (EN default, PT, ES) — cluster jewel box."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1474 — Open Cluster Atlas</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#1d3a6e,transparent),radial-gradient(820px 520px at 112% 112%,#312e5f,transparent),#040914;color:#eff6ff}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#dbeafe;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#93c5fd,#c4b5fd);color:#0a1630}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#a9c3e8;max-width:760px;line-height:1.55}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);box-shadow:0 18px 50px rgba(0,0,0,.35)}
.controls{display:flex;flex-wrap:wrap;gap:22px;align-items:end;margin-top:20px}
.controls label{display:flex;flex-direction:column;gap:8px;font-size:13px;text-transform:uppercase;letter-spacing:.07em;color:#a9c3e8;flex:1 1 220px;min-width:0}
.controls output{font-size:30px;font-weight:800;color:#eff6ff;letter-spacing:0;text-transform:none}
input[type=range]{width:100%;accent-color:#93c5fd}
.grid{display:grid;grid-template-columns:1.55fr 1fr;gap:18px;margin-top:18px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.box{background:linear-gradient(160deg,rgba(147,197,253,.16),rgba(255,255,255,.04) 45%,rgba(196,181,253,.12));border:1px solid rgba(147,197,253,.35);border-radius:22px;padding:16px}
.gems{display:grid;grid-template-columns:repeat(auto-fill,minmax(148px,1fr));gap:14px}
.gem{border:1px solid rgba(255,255,255,.14);background:rgba(4,10,24,.55);border-radius:18px;padding:14px 10px 12px;color:#eff6ff;cursor:pointer;text-align:center;min-width:0}
.gem:hover{border-color:#93c5fd}.gem.sel{border-color:#93c5fd;box-shadow:0 0 0 2px rgba(147,197,253,.55),0 0 26px rgba(147,197,253,.35)}
.facet{width:64px;height:64px;margin:0 auto 10px;clip-path:polygon(50% 0,100% 32%,78% 100%,22% 100%,0 32%);background:linear-gradient(145deg,#fff8,var(--c) 42%,#0b1c3d 115%);filter:drop-shadow(0 0 12px var(--c))}
.gem strong{display:block;font-size:14px;line-height:1.25;overflow-wrap:anywhere}
.gem span{display:inline-block;margin-top:8px;padding:3px 10px;border-radius:999px;background:rgba(147,197,253,.18);color:#bfdbfe;font-size:12px;font-weight:700}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:12px;margin-bottom:16px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:14px;min-width:0}
.kpi b{font-size:24px;display:block;overflow-wrap:anywhere}.kpi span{color:#a9c3e8;font-size:11px;text-transform:uppercase;letter-spacing:.08em}
.rows{display:flex;flex-direction:column;gap:8px}
.row{display:flex;flex-wrap:wrap;gap:6px;justify-content:space-between;padding:10px 13px;border-radius:13px;background:rgba(255,255,255,.06)}
.row span{color:#a9c3e8}.row b{text-align:right}
textarea{width:100%;min-height:118px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#030a1a;color:#eff6ff;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#93c5fd,#c4b5fd);color:#0a1630;cursor:pointer;margin-top:12px}
.note{color:#8fb0dd;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1474 · ✦</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card controls" aria-label="controls">
<label><span data-i18n="latitude"></span><output id="lat-out">-23.5°</output>
<input id="lat" type="range" min="-65" max="65" step="0.5" value="-23.5"></label>
<label><span data-i18n="min_stars"></span><output id="stars-out">0</output>
<input id="minstars" type="range" min="0" max="1000" step="50" value="0"></label>
</section>
<div class="grid">
<section class="card"><h2 data-i18n="jewelbox"></h2><div class="box"><div class="gems" id="gems"></div></div>
<p class="note" data-i18n="jewelboxhint"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="shown"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="nearest"></span><b id="k-nearest">–</b></div>
<div class="kpi"><span data-i18n="youngest"></span><b id="k-youngest">–</b></div>
<div class="kpi"><span data-i18n="best"></span><b id="k-best">–</b></div></div>
<h2 data-i18n="detail"></h2><div class="rows" id="detail"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
"en":{"title":"Open Cluster Atlas","subtitle":"A jewel box of real open star clusters — Pleiades, Hyades, the Jewel Box itself — with derived sizes, densities, best months and a visibility score for your latitude. Private and offline.","latitude":"Observer latitude","min_stars":"Minimum stars","jewelbox":"The jewel box","jewelboxhint":"Each gem is a cluster, ranked by visibility from your latitude. Click a gem to inspect it; move the sliders and the box re-ranks itself.","indicators":"Atlas indicators","shown":"Clusters shown","nearest":"Nearest","youngest":"Youngest","best":"Best visibility","detail":"Gem detail","constellation":"Constellation","distance":"Distance","age":"Age","stars":"Stars","angular":"Angular diameter","magnitude":"Magnitude","diameter":"Linear diameter","density":"Density / 1,000 ly³","best_month":"Best month","altitude":"Max altitude","visibility":"Visibility score","ra":"Right ascension","dec":"Declination","try":"Catalogue your clusters","tryhint":"Paste JSON like the example ({\\"clusters\\":[...]}) and analyze locally.","analyze":"Analyze","limits":"Honest limits: catalogue values are rounded published approximations and the score is a simple planning heuristic — it does not replace a planetarium, current ephemerides or a dark sky.","ok":"Atlas updated.","err":"Invalid JSON or clusters.","months":"Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec","ly":"ly","myr":"Myr","arcmin":"arcmin","never_rises":"never rises"},
"pt":{"title":"Atlas de Aglomerados Abertos","subtitle":"Uma caixa de joias de aglomerados abertos reais — Plêiades, Híades, a própria Caixa de Joias — com tamanhos derivados, densidades, melhores meses e escore de visibilidade para a sua latitude. Privado e offline.","latitude":"Latitude do observador","min_stars":"Mínimo de estrelas","jewelbox":"A caixa de joias","jewelboxhint":"Cada gema é um aglomerado, ordenado pela visibilidade da sua latitude. Clique numa gema para inspecionar; mova os controles e a caixa se reordena.","indicators":"Indicadores do atlas","shown":"Aglomerados exibidos","nearest":"Mais próximo","youngest":"Mais jovem","best":"Melhor visibilidade","detail":"Detalhe da gema","constellation":"Constelação","distance":"Distância","age":"Idade","stars":"Estrelas","angular":"Diâmetro angular","magnitude":"Magnitude","diameter":"Diâmetro linear","density":"Densidade / 1.000 al³","best_month":"Melhor mês","altitude":"Altitude máxima","visibility":"Escore de visibilidade","ra":"Ascensão reta","dec":"Declinação","try":"Catalogue seus aglomerados","tryhint":"Cole JSON como o exemplo ({\\"clusters\\":[...]}) e analise localmente.","analyze":"Analisar","limits":"Limites honestos: os valores de catálogo são aproximações publicadas arredondadas e o escore é uma heurística simples de planejamento — não substitui planetário, efemérides atuais nem um céu escuro.","ok":"Atlas atualizado.","err":"JSON ou aglomerados inválidos.","months":"jan,fev,mar,abr,mai,jun,jul,ago,set,out,nov,dez","ly":"anos-luz","myr":"Myr","arcmin":"arcmin","never_rises":"nunca nasce"},
"es":{"title":"Atlas de Cúmulos Abiertos","subtitle":"Un joyero de cúmulos abiertos reales — Pléyades, Híades, el propio Joyero — con tamaños derivados, densidades, mejores meses y puntuación de visibilidad para tu latitud. Privado y sin conexión.","latitude":"Latitud del observador","min_stars":"Mínimo de estrellas","jewelbox":"El joyero","jewelboxhint":"Cada gema es un cúmulo, ordenado por visibilidad desde tu latitud. Haz clic en una gema para inspeccionarla; mueve los controles y el joyero se reordena.","indicators":"Indicadores del atlas","shown":"Cúmulos mostrados","nearest":"Más cercano","youngest":"Más joven","best":"Mejor visibilidad","detail":"Detalle de la gema","constellation":"Constelación","distance":"Distancia","age":"Edad","stars":"Estrellas","angular":"Diámetro angular","magnitude":"Magnitud","diameter":"Diámetro lineal","density":"Densidad / 1.000 al³","best_month":"Mejor mes","altitude":"Altitud máxima","visibility":"Puntuación de visibilidad","ra":"Ascensión recta","dec":"Declinación","try":"Cataloga tus cúmulos","tryhint":"Pega JSON como el ejemplo ({\\"clusters\\":[...]}) y analiza localmente.","analyze":"Analizar","limits":"Límites honestos: los valores de catálogo son aproximaciones publicadas redondeadas y la puntuación es una heurística sencilla de planificación — no sustituye un planetario, efemérides actuales ni un cielo oscuro.","ok":"Atlas actualizado.","err":"JSON o cúmulos no válidos.","months":"ene,feb,mar,abr,may,jun,jul,ago,sep,oct,nov,dic","ly":"años luz","myr":"Myr","arcmin":"arcmin","never_rises":"nunca sale"}};
let lang=localStorage.getItem("ara1474-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0,source=null,timer=null;
const COLORS=["#93c5fd","#c4b5fd","#fcd34d","#67e8f9","#f9a8d4","#a7f3d0","#fca5a5","#93c5fd","#e0e7ff","#fde68a","#a5b4fc","#bae6fd"];
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang],months=t.months.split(",");
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-nearest").textContent=d.nearest_ly+" "+t.ly;
 document.getElementById("k-youngest").textContent=d.youngest_myr+" "+t.myr;
 document.getElementById("k-best").textContent=d.best_visibility;
 document.getElementById("gems").innerHTML=d.clusters.map((c,i)=>
  '<button class="gem'+(i===sel?" sel":"")+'" data-i="'+i+'"><div class="facet" style="--c:'+COLORS[i%COLORS.length]+'"></div><strong>'+esc(c.name)+'</strong><span>'+esc(c.constellation)+' · '+c.visibility+'</span></button>').join("");
 const c=d.clusters[Math.min(sel,d.clusters.length-1)];
 const rows=[[t.constellation,c.constellation],[t.ra,c.ra_h+" h"],[t.dec,c.dec_deg+"°"],
  [t.distance,c.distance_ly+" "+t.ly],[t.age,c.age_myr+" "+t.myr],[t.stars,c.stars],
  [t.angular,c.angular_arcmin+" "+t.arcmin],[t.magnitude,c.magnitude],
  [t.diameter,c.diameter_ly+" "+t.ly],[t.density,c.density_per_1000_ly3],
  [t.best_month,months[c.best_month-1]],
  [t.altitude,c.max_altitude_deg>0?c.max_altitude_deg+"°":t.never_rises],
  [t.visibility,c.visibility+" / 100"]];
 document.getElementById("detail").innerHTML=rows.map(r=>'<div class="row"><span>'+esc(r[0])+'</span><b>'+esc(r[1])+'</b></div>').join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
async function refresh(){if(!source)return;
 const lat=+document.getElementById("lat").value, ms=+document.getElementById("minstars").value;
 document.getElementById("lat-out").textContent=lat.toFixed(1)+"°";
 document.getElementById("stars-out").textContent=ms;
 try{const r=await fetch("/api/atlas",{method:"POST",headers:{"Content-Type":"application/json"},
   body:JSON.stringify({clusters:source,latitude:lat,min_stars:ms})});
  if(!r.ok)throw 0; data=await r.json(); sel=0; render();}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}}
["lat","minstars"].forEach(id=>document.getElementById(id).addEventListener("input",()=>{
 clearTimeout(timer); timer=setTimeout(refresh,180);}));
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1474-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const parsed=JSON.parse(document.getElementById("input").value);
  source=parsed.clusters||parsed; await refresh();
  document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;source=d.clusters;apply();});
document.getElementById("input").value=JSON.stringify({clusters:[{name:"Pleiades (M45)",constellation:"Taurus",ra_h:3.78,dec_deg:24.12,distance_ly:444,age_myr:100,stars:1000,angular_arcmin:110,magnitude:1.6}]},null,2);
apply();
</script></body></html>
"""

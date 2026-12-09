// INSERT COMPONENTS — the vertical 1080x1920 motion-graphics set for Tal's explainers (2026-12-09).
//
// Every component is a function (props, ctx) -> { css, html, js } that becomes ONE standalone HyperFrames
// composition (GSAP, one paused timeline registered as window.__timelines["ins"], local fonts, no network).
// system/scripts/inserts-lib.mjs assembles + renders it (ProRes 4444 alpha .mov for overlays, .mp4 for "full"),
// and system/scripts/apply-inserts.mjs lays it on the film at its word. Docs: skills/tal-video-editor/MOTION.md.
//
// House rules baked in (formats/nas-explainer.md TOP LESSONS): gold is #FACC27 and only #FACC27; Anton for the big
// word / number, Montserrat 800 for labels, Inter for body; a country gets its real flag (flag-icons, MIT); NO
// Palestinian flag graphic (TOP LESSON 4) - flag-pop refuses "ps"; a card that carries words is "nocap" (TOP LESSON 7,
// never a white caption on a white card). Safe area for Reels: text stays inside x 70..1010, y 250..1600, and out of
// the caption band (y ~1200-1350) unless the insert is nocap; the logo owns the top-right corner (stamp-logo y 190).
//
// Reused from the HyperFrames registry (installed with `hyperframes add`, read, re-laid out for 9:16):
//   count-up          -> the counter's precomputed frame rows (deterministic under any seek) + the landing pulse
//   headline-slam     -> kinetic-headline's 1.7 -> 1 expo slam and three-frame stage shake
//   lt-accent-underline -> lower-third's name-rise / rule-draw / role-fade envelope
// Reused from this repo: system/tools/maps/geo/countries.geojson (Natural Earth, public domain) and geomap.py's
// colours (ocean 9,24,38 / land 40,52,64 / borders 128,144,160 / gold) for map-flyto.
import { readFileSync, existsSync } from "node:fs";
import { join, dirname, basename, extname } from "node:path";
import { fileURLToPath } from "node:url";

export const HERE = dirname(fileURLToPath(import.meta.url)).replace(/\\/g, "/");
export const ASSETS = join(HERE, "assets").replace(/\\/g, "/");
export const COMPONENTS_VERSION = "2026-12-09.1";
const GOLD = "#FACC27", INK = "#0B0F14";
const GEO = join(HERE, "..", "tools", "maps", "geo", "countries.geojson");

// --------------------------------------------------------------------------------------------- small helpers
const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const J = (v) => JSON.stringify(v);
const ANCHOR = { top: 700, overlay: 820, bottom: 1440, full: 820, pip: 560 };   // default vertical centre per layout

let _geo = null;
const geo = () => (_geo ??= JSON.parse(readFileSync(GEO, "utf8")).features);

/** "il" | "IL" | "Israel" -> { iso: "il", name: "Israel" }  (Natural Earth NAME / ISO_A2 / ISO_A2_EH / ADMIN) */
export function country(q) {
  const s = String(q || "").trim().toLowerCase();
  if (!s) throw new Error("country: empty");
  const f = geo().find((x) => {
    const p = x.properties;
    return [p.ISO_A2, p.ISO_A2_EH, p.NAME, p.ADMIN, p.NAME_LONG].some((v) => String(v || "").toLowerCase() === s);
  });
  const iso = (f ? (f.properties.ISO_A2 !== "-99" ? f.properties.ISO_A2 : f.properties.ISO_A2_EH) : s).toLowerCase();
  return { iso, name: f ? f.properties.NAME : q, feature: f };
}

/** flag asset for an ISO code. Refuses the Palestinian flag (nas-explainer TOP LESSON 4, LESSONS L5227). */
export function flagAsset(q) {
  const c = country(q);
  if (c.iso === "ps") throw new Error("flag: no Palestinian flag graphic (nas-explainer TOP LESSON 4) - keep the words and the real footage");
  const p = join(ASSETS, "flags", `${c.iso}.svg`);
  if (!existsSync(p)) throw new Error(`flag: no flag file for '${q}' (${c.iso}.svg)`);
  return { src: p, name: `flag-${c.iso}.svg`, iso: c.iso, country: c.name };
}

// A few places in Israel, so a plan can say "city": "Nazareth" without coordinates (lon, lat; WGS84, Wikipedia).
export const PLACES = {
  nazareth: [35.3035, 32.6996], jerusalem: [35.2137, 31.7683], "tel aviv": [34.7818, 32.0853], haifa: [34.9896, 32.794],
  eilat: [34.9519, 29.5577], "beer sheva": [34.7913, 31.2518], "be'er sheva": [34.7913, 31.2518], tiberias: [35.5312, 32.7922],
  akko: [35.0818, 32.9281], acre: [35.0818, 32.9281], jaffa: [34.7522, 32.0504], safed: [35.4956, 32.9646], netanya: [34.8532, 32.3215],
  "kafr kanna": [35.3436, 32.7466], "abu ghosh": [35.1103, 31.8056], ramla: [34.8667, 31.9275], lod: [34.8953, 31.9516],
};

const num = (v) => (typeof v === "number" ? v : Number(String(v).replace(/[^0-9.\-]/g, "")));
const decimalsOf = (v) => { const m = String(v).match(/\.(\d+)/); return m ? m[1].length : 0; };

// --------------------------------------------------------------------------------------------- the components
// Each returns { css, html, js, dur, layout, alpha, nocap, blurBehind, sfx:[{id,t}], hit, assets:[{src,name}] }.
// `js` runs inside document.fonts.ready with `tl`, `D` (duration), `OUT` (exit start) and helpers fit(), rows().
export const COMPONENTS = {
  // ------------------------------------------------------------------ BIG NUMBER: the number IS the shot
  "big-number"(p, ctx) {
    const Y = ctx.anchorY, val = num(p.value), dec = p.decimals ?? decimalsOf(p.value), from = num(p.from ?? 0);
    return {
      dur: 2.8, hit: 0, nocap: true,
      sfx: [{ id: "sfx-mg-mg_counter", t: 0.04 }, { id: "sfx-mg-mg_chime", t: (D) => Math.min(1.1, D * 0.38) }],
      css: `.scrim{position:absolute;inset:0;background:radial-gradient(ellipse 780px 600px at 540px ${Y}px,rgba(0,0,0,.72),rgba(0,0,0,.5) 55%,rgba(0,0,0,0) 100%)}
        .stack{position:absolute;left:110px;width:860px;top:${Y - 330}px;height:660px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
        .lead{font:italic 600 54px/1.1 Inter;color:#fff;text-shadow:0 3px 14px rgba(0,0,0,.8);margin-bottom:6px}
        .num{font:400 280px/0.95 Anton;color:${GOLD};white-space:nowrap;display:inline-block;text-align:center;text-shadow:0 10px 34px rgba(0,0,0,.6);font-variant-numeric:tabular-nums}
        .lab{font:800 60px/1.08 Montserrat;color:#fff;text-transform:uppercase;letter-spacing:.02em;max-width:860px;text-shadow:0 4px 18px rgba(0,0,0,.85);margin-top:14px}`,
      html: `<div class="scrim" id="scrim"></div><div class="stack">${p.lead ? `<div class="lead" id="lead">${esc(p.lead)}</div>` : ""}
        <div class="num" id="num"></div>${p.label ? `<div class="lab" id="lab">${esc(p.label)}</div>` : ""}</div>`,
      js: `const NUM=document.getElementById("num"), FINAL=${J((p.prefix || "") + fmt(val, dec) + (p.suffix || ""))};
        NUM.textContent=FINAL; fit(NUM,860); NUM.style.minWidth=NUM.offsetWidth+"px";
        const COUNT=Math.min(1.1,D*0.38), R=rows(${from},${val},COUNT,${dec},${J(p.prefix || "")},${J(p.suffix || "")});
        const lab=document.getElementById("lab"); if(lab) fit(lab,860,170);
        tl.fromTo("#scrim",{opacity:0},{opacity:1,duration:0.22,ease:"power2.out"},0);
        if(document.getElementById("lead")) tl.fromTo("#lead",{opacity:0,y:24},{opacity:1,y:0,duration:0.3,ease:"power3.out"},0);
        tl.fromTo(NUM,{opacity:0,scale:0.6},{opacity:1,scale:1,duration:0.28,ease:"back.out(1.8)"},0);
        R.forEach((r,i)=>tl.set(NUM,{textContent:r},COUNT*i/(R.length-1)));
        tl.to(NUM,{scale:1.08,duration:0.14,ease:"power3.out"},COUNT); tl.to(NUM,{scale:1,duration:0.16,ease:"power2.out"},COUNT+0.14);
        if(lab) tl.fromTo(lab,{opacity:0,y:30},{opacity:1,y:0,duration:0.32,ease:"power3.out"},Math.max(0.1,COUNT-0.25));
        tl.to(".stack > *",{opacity:0,y:-36,duration:0.28,ease:"power2.in"},OUT); tl.to("#scrim",{opacity:0,duration:0.3},OUT);`,
    };
  },

  // ------------------------------------------------------------------ COUNTER: a compact card that ticks up (caption slot stays free)
  counter(p, ctx) {
    const Y = ctx.layout === "overlay" ? ctx.anchorY : (ctx.layout === "bottom" ? 1450 : 560), val = num(p.value), dec = p.decimals ?? decimalsOf(p.value);
    return {
      dur: 2.6, hit: 0, nocap: false,
      sfx: [{ id: "sfx-mg-mg_counter", t: 0.1 }, { id: "sfx-mg-mg_chime", t: (D) => 0.1 + Math.min(1.2, D * 0.45) }],
      css: `.card{position:absolute;left:140px;width:800px;top:${Y - 165}px;height:330px;box-sizing:border-box;border-radius:38px;background:rgba(11,15,20,.84);border:3px solid rgba(250,204,39,.75);box-shadow:0 18px 60px rgba(0,0,0,.45);display:flex;flex-direction:column;align-items:center;justify-content:center}
        .lab{font:800 42px/1.1 Montserrat;color:${GOLD};text-transform:uppercase;letter-spacing:.08em;white-space:nowrap;display:inline-block}
        .num{font:400 196px/1 Anton;color:#fff;white-space:nowrap;display:inline-block;text-align:center;margin-top:6px}`,
      html: `<div class="card" id="card">${p.label ? `<div class="lab" id="lab">${esc(p.label)}</div>` : ""}<div class="num" id="num"></div></div>`,
      js: `const NUM=document.getElementById("num"), FINAL=${J((p.prefix || "") + fmt(val, dec) + (p.suffix || ""))};
        NUM.textContent=FINAL; fit(NUM,720); NUM.style.minWidth=NUM.offsetWidth+"px"; const lab=document.getElementById("lab"); if(lab) fit(lab,720);
        const COUNT=Math.min(1.2,D*0.45), R=rows(${num(p.from ?? 0)},${val},COUNT,${dec},${J(p.prefix || "")},${J(p.suffix || "")});
        tl.fromTo("#card",{opacity:0,y:-40,scale:0.94},{opacity:1,y:0,scale:1,duration:0.32,ease:"back.out(1.6)"},0);
        R.forEach((r,i)=>tl.set(NUM,{textContent:r},0.1+COUNT*i/(R.length-1)));
        tl.to(NUM,{scale:1.1,duration:0.13,ease:"power3.out"},0.1+COUNT); tl.to(NUM,{scale:1,duration:0.16,ease:"power2.out"},0.23+COUNT);
        tl.to("#card",{opacity:0,y:-30,duration:0.26,ease:"power2.in"},OUT);`,
    };
  },

  // ------------------------------------------------------------------ WAFFLE: "8 in 10" / "78.7%" as dots
  waffle(p) {
    const total = p.total ?? 100, v = num(p.value), n = Math.floor(v + 1e-9), frac = +(v - n).toFixed(3);
    const cols = total === 100 ? 10 : 5, rowsN = Math.ceil(total / cols), dot = total === 100 ? 58 : 150, gap = total === 100 ? 18 : 36;
    const W = cols * dot + (cols - 1) * gap, H = rowsN * dot + (rowsN - 1) * gap, top = total === 100 ? 570 : 640;
    const shown = p.display ?? (total === 100 ? `${p.value}%` : `${p.value} IN ${total}`);
    let dots = "";
    for (let i = 0; i < total; i++) {
      const x = (i % cols) * (dot + gap), y = Math.floor(i / cols) * (dot + gap);
      const f = i < n ? 1 : i === n ? frac : 0;
      dots += `<div class="d" style="left:${x}px;top:${y}px"><div class="f${f > 0 ? " on" : ""}" style="${f > 0 && f < 1 ? `clip-path:inset(0 ${((1 - f) * 100).toFixed(1)}% 0 0)` : ""}"></div></div>`;
    }
    return {
      dur: 3.2, hit: 0, nocap: true,
      sfx: [{ id: "sfx-mg-mg_fill", t: 0.32 }],
      css: `.bg{position:absolute;inset:0;background:rgba(6,9,14,.82)}
        .pct{position:absolute;left:100px;width:880px;top:${top - 250}px;height:230px;display:flex;align-items:flex-end;justify-content:center}
        .pct span{font:400 210px/1 Anton;color:${GOLD};white-space:nowrap;display:inline-block}
        .grid{position:absolute;left:${(1080 - W) / 2}px;top:${top}px;width:${W}px;height:${H}px}
        .d{position:absolute;width:${dot}px;height:${dot}px;border-radius:50%;background:rgba(255,255,255,.2)}
        .f{position:absolute;inset:0;border-radius:50%;background:${GOLD};opacity:0}
        .lab{position:absolute;left:100px;width:880px;top:${top + H + 40}px;text-align:center;font:800 56px/1.12 Montserrat;color:#fff;text-transform:uppercase}`,
      html: `<div class="bg" id="bg"></div><div class="pct"><span id="pct">${esc(shown)}</span></div><div class="grid" id="grid">${dots}</div>${p.label ? `<div class="lab" id="lab">${esc(p.label)}</div>` : ""}`,
      js: `fit(document.getElementById("pct"),880); const lab=document.getElementById("lab"); if(lab) fit(lab,880,${1500 - (top + H + 40)});
        tl.fromTo("#bg",{opacity:0},{opacity:1,duration:0.22},0);
        tl.fromTo(".d",{scale:0},{scale:1,duration:0.22,ease:"back.out(2)",stagger:{each:${(0.3 / total).toFixed(4)}}},0.04);
        const F=document.querySelectorAll(".f.on"), FILL=Math.min(1.2,D*0.36);
        tl.fromTo(F,{opacity:0,scale:0.3},{opacity:1,scale:1,duration:0.16,ease:"back.out(2.4)",stagger:{each:FILL/Math.max(1,F.length)}},0.34);
        tl.fromTo("#pct",{opacity:0,y:30},{opacity:1,y:0,duration:0.3,ease:"power3.out"},0.1);
        tl.to("#pct",{scale:1.08,duration:0.12},0.34+FILL); tl.to("#pct",{scale:1,duration:0.16},0.46+FILL);
        if(lab) tl.fromTo(lab,{opacity:0,y:26},{opacity:1,y:0,duration:0.3,ease:"power3.out"},0.5);
        tl.to(["#grid","#pct",lab].filter(Boolean),{opacity:0,duration:0.26,ease:"power2.in"},OUT); tl.to("#bg",{opacity:0,duration:0.3},OUT);`,
    };
  },

  // ------------------------------------------------------------------ TIMELINE: years down a vertical line (9:16 reads top to bottom)
  timeline(p) {
    const items = (p.items || []).slice(0, 6), n = items.length || 1, y0 = p.title ? 430 : 330, y1 = 1500, step = (y1 - y0) / n;
    if (!items.length) throw new Error("timeline: props.items = [{year, label}, ...] (1-6)");
    const rows_ = items.map((it, i) => { const y = y0 + (i + 0.5) * step;
      return `<div class="dot" id="dt${i}" style="top:${y - 20}px"></div><div class="it" id="it${i}" style="top:${y - 62}px"><div class="yr">${esc(it.year)}</div><div class="tx" id="tx${i}">${esc(it.label)}</div></div>`; }).join("");
    return {
      dur: +(0.7 + n * 0.75 + 0.9).toFixed(2), hit: 0, nocap: true,
      sfx: items.map((_, i) => ({ id: "sfx-mg-mg_pop", t: +(0.35 + i * 0.75).toFixed(2) })),
      css: `.bg{position:absolute;inset:0;background:rgba(6,10,16,.9)}
        .title{position:absolute;left:90px;width:900px;top:250px;text-align:center;font:800 56px/1.1 Montserrat;color:#fff;text-transform:uppercase;white-space:nowrap}
        .line{position:absolute;left:176px;width:8px;top:${y0}px;height:${y1 - y0}px;background:rgba(255,255,255,.25);border-radius:4px}
        .fill{position:absolute;left:176px;width:8px;top:${y0}px;height:${y1 - y0}px;background:${GOLD};border-radius:4px;transform-origin:50% 0%}
        .dot{position:absolute;left:160px;width:40px;height:40px;border-radius:50%;background:${INK};border:7px solid ${GOLD};box-sizing:border-box}
        .it{position:absolute;left:240px;width:770px}
        .yr{font:400 100px/1 Anton;color:${GOLD}}
        .tx{font:600 44px/1.18 Inter;color:#fff;margin-top:8px;max-height:110px;overflow:hidden}`,
      html: `<div class="bg" id="bg"></div>${p.title ? `<div class="title" id="ttl">${esc(p.title)}</div>` : ""}<div class="line"></div><div class="fill" id="fill"></div>${rows_}`,
      js: `const t=document.getElementById("ttl"); if(t) fit(t,900); for(let i=0;i<${n};i++) fit(document.getElementById("tx"+i),770,110);
        tl.fromTo("#bg",{opacity:0},{opacity:1,duration:0.22},0); if(t) tl.fromTo(t,{opacity:0,y:20},{opacity:1,y:0,duration:0.3},0.05);
        tl.fromTo("#fill",{scaleY:0},{scaleY:1,duration:${(0.35 + n * 0.75).toFixed(2)},ease:"none"},0.15);
        for(let i=0;i<${n};i++){ const at=0.35+i*0.75;
          tl.fromTo("#dt"+i,{scale:0},{scale:1,duration:0.24,ease:"back.out(2.6)"},at);
          tl.fromTo("#it"+i,{opacity:0,x:40},{opacity:1,x:0,duration:0.3,ease:"power3.out"},at);
          if(i>0) tl.to("#it"+(i-1),{opacity:0.55,duration:0.25},at); }
        tl.to(["#bg",".line","#fill",".dot",".it",t].filter(Boolean),{opacity:0,duration:0.28,ease:"power2.in"},OUT);`,
    };
  },

  // ------------------------------------------------------------------ KINETIC HEADLINE: 2-3 key words, Anton, gold emphasis
  "kinetic-headline"(p, ctx) {
    const words = (Array.isArray(p.words) ? p.words : String(p.text || "").trim().split(/\s+/)).filter(Boolean);
    if (!words.length) throw new Error("kinetic-headline: props.text");
    let lines = words.length <= 3 ? words : [words.slice(0, Math.ceil(words.length / 3)), words.slice(Math.ceil(words.length / 3), Math.ceil(2 * words.length / 3)), words.slice(Math.ceil(2 * words.length / 3))].map((a) => a.join(" "));
    const gold = new Set((p.gold ?? [lines[lines.length - 1]]).map((w) => String(w).toLowerCase()));
    const Y = ctx.anchorY;
    return {
      dur: 2.4, hit: 0, nocap: true,
      sfx: lines.map((_, i) => ({ id: "sfx-rami-stamp", t: +(0.12 + i * 0.22).toFixed(2) })),
      css: `.scrim{position:absolute;inset:0;background:radial-gradient(ellipse 800px 640px at 540px ${Y}px,rgba(0,0,0,.7),rgba(0,0,0,.45) 55%,rgba(0,0,0,0) 100%)}
        .stage{position:absolute;left:100px;width:880px;top:${Y - 380}px;height:760px;display:flex;flex-direction:column;align-items:center;justify-content:center}
        .w{font:400 230px/0.94 Anton;text-transform:uppercase;white-space:nowrap;display:block;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.65)}
        .w.g{color:${GOLD}}`,
      html: `<div class="scrim" id="scrim"></div><div class="stage" id="stage">${lines.map((w, i) => `<span class="w${gold.has(w.toLowerCase()) ? " g" : ""}" id="w${i}">${esc(w)}</span>`).join("")}</div>`,
      js: `const L=${lines.length}; let tot=0; for(let i=0;i<L;i++){ const e=document.getElementById("w"+i); fit(e,880); tot+=e.offsetHeight; }
        if(tot>740){ const k=740/tot; for(let i=0;i<L;i++){ const e=document.getElementById("w"+i); e.style.fontSize=(parseFloat(getComputedStyle(e).fontSize)*k)+"px"; } }
        tl.fromTo("#scrim",{opacity:0},{opacity:1,duration:0.2},0);
        for(let i=0;i<L;i++){ const at=i*0.22, F=1/30;
          tl.fromTo("#w"+i,{opacity:0,scale:1.7},{opacity:1,scale:1,duration:0.3,ease:"expo.out"},at);
          tl.to("#stage",{x:7,y:-4,duration:F},at+0.12); tl.to("#stage",{x:-5,y:3,duration:F},at+0.12+F); tl.to("#stage",{x:0,y:0,duration:F},at+0.12+2*F); }
        tl.to("#stage",{y:-50,opacity:0,duration:0.28,ease:"power3.in"},OUT); tl.to("#scrim",{opacity:0,duration:0.3},OUT);`,
    };
  },

  // ------------------------------------------------------------------ LOWER THIRD: name + role (+ flag)
  "lower-third"(p, ctx) {
    const Y = ctx.layout === "top" ? 360 : ctx.layout === "bottom" ? 1370 : ctx.anchorY, f = p.flag ? flagAsset(p.flag) : null, X = f ? 196 : 70;
    return {
      dur: 3.2, hit: 0, nocap: false, assets: f ? [f] : [],
      sfx: [{ id: "sfx-rami-whoosh-short", t: 0.02 }],
      css: `.plate{position:absolute;left:0;width:1080px;top:${Y - 40}px;height:250px;background:linear-gradient(90deg,rgba(0,0,0,.62),rgba(0,0,0,.35) 60%,rgba(0,0,0,0))}
        .flag{position:absolute;left:70px;top:${Y + 6}px;width:100px;height:75px;border-radius:12px;border:4px solid #fff;overflow:hidden;box-shadow:0 6px 20px rgba(0,0,0,.5)}
        .flag img{width:100%;height:100%;object-fit:cover;display:block}
        .name{position:absolute;left:${X}px;top:${Y}px;font:800 68px/1.05 Montserrat;color:#fff;text-transform:uppercase;white-space:nowrap;display:inline-block;text-shadow:0 3px 14px rgba(0,0,0,.6)}
        .rule{position:absolute;left:${X}px;top:${Y + 90}px;height:8px;border-radius:4px;background:${GOLD};transform-origin:0% 50%}
        .role{position:absolute;left:${X}px;top:${Y + 114}px;font:600 44px/1.15 Inter;color:rgba(255,255,255,.94);white-space:nowrap;display:inline-block;text-shadow:0 3px 12px rgba(0,0,0,.6)}`,
      html: `<div class="plate" id="plate"></div>${f ? `<div class="flag" id="flag"><img src="${f.name}"/></div>` : ""}<div class="name" id="name">${esc(p.name)}</div><div class="rule" id="rule"></div>${p.role ? `<div class="role" id="role">${esc(p.role)}</div>` : ""}`,
      js: `const nm=document.getElementById("name"); fit(nm,${1010 - X}); const rl=document.getElementById("role"); if(rl) fit(rl,${1010 - X});
        document.getElementById("rule").style.width=Math.max(260,Math.min(${1010 - X},nm.offsetWidth))+"px";
        tl.fromTo("#plate",{opacity:0},{opacity:1,duration:0.3},0);
        if(document.getElementById("flag")) tl.fromTo("#flag",{scale:0,rotation:-12},{scale:1,rotation:0,duration:0.34,ease:"back.out(2.2)"},0.05);
        tl.fromTo(nm,{y:40,opacity:0},{y:0,opacity:1,duration:0.5,ease:"power3.out"},0.08);
        tl.fromTo("#rule",{scaleX:0},{scaleX:1,duration:0.45,ease:"power4.out"},0.26);
        if(rl) tl.fromTo(rl,{y:20,opacity:0},{y:0,opacity:1,duration:0.42,ease:"power3.out"},0.4);
        if(rl) tl.to(rl,{opacity:0,duration:0.24,ease:"power2.in"},OUT-0.06); tl.to("#rule",{scaleX:0,duration:0.26,ease:"power2.in"},OUT-0.03);
        tl.to([nm,"#flag","#plate"].filter((s)=>typeof s!=="string"||document.querySelector(s)),{y:-14,opacity:0,duration:0.28,ease:"power2.in"},OUT);`,
    };
  },

  // ------------------------------------------------------------------ FLAG POP: the country's flag on the word that names it
  "flag-pop"(p) {
    const f = flagAsset(p.country), x = (p.x ?? 0.5) * 1080, y = (p.y ?? 0.45) * 1920, w = p.size ?? 320, h = Math.round(w * 0.75);
    const label = p.label === false ? "" : (p.label ?? f.country);
    return {
      dur: 1.8, hit: 0, nocap: false, assets: [f],
      sfx: [{ id: "sfx-mg-mg_pop", t: 0.0 }],
      css: `.fl{position:absolute;left:${x - w / 2 - 12}px;top:${y - h / 2 - 12}px;width:${w}px;height:${h}px;border:12px solid #fff;border-radius:22px;overflow:hidden;box-shadow:0 14px 44px rgba(0,0,0,.55);background:#fff}
        .fl img{width:100%;height:100%;object-fit:cover;display:block}
        .lb{position:absolute;left:70px;width:940px;top:${y + h / 2 + 34}px;text-align:center}
        .lb span{font:800 64px/1 Montserrat;color:#fff;text-transform:uppercase;letter-spacing:.04em;white-space:nowrap;display:inline-block;text-shadow:0 4px 16px rgba(0,0,0,.85),0 0 3px #000}`,
      html: `<div class="fl" id="fl"><img src="${f.name}"/></div>${label ? `<div class="lb"><span id="lb">${esc(label)}</span></div>` : ""}`,
      js: `const lb=document.getElementById("lb"); if(lb) fit(lb,940);
        tl.fromTo("#fl",{scale:0,rotation:-16},{scale:1,rotation:-4,duration:0.38,ease:"back.out(2.4)"},0);
        tl.to("#fl",{rotation:-2,duration:Math.max(0.2,OUT-0.5),ease:"sine.inOut"},0.4);
        if(lb) tl.fromTo(lb,{opacity:0,y:20,scale:0.8},{opacity:1,y:0,scale:1,duration:0.26,ease:"back.out(2)"},0.12);
        tl.to("#fl",{scale:0,rotation:8,duration:0.24,ease:"back.in(2)"},OUT); if(lb) tl.to(lb,{opacity:0,duration:0.2},OUT);`,
    };
  },

  // ------------------------------------------------------------------ QUOTE CARD: the person's words on a white card over blurred footage
  "quote-card"(p, ctx) {
    const Y = ctx.anchorY, words = String(p.quote || "").split(/\s+/).filter(Boolean), hi = hiSet(p.highlight);
    return {
      dur: 3.6, hit: 0, nocap: true, blurBehind: true,
      sfx: [{ id: "sfx-ghost-cc0-paper-flip", t: 0.0 }],
      css: `.card{position:absolute;left:90px;width:900px;top:${Y - 360}px;box-sizing:border-box;padding:96px 64px 58px;background:#fff;border-radius:34px;box-shadow:0 24px 70px rgba(0,0,0,.5)}
        .qm{position:absolute;left:52px;top:-58px;width:116px;height:116px;border-radius:50%;background:${INK};box-shadow:0 8px 24px rgba(0,0,0,.35);overflow:hidden}
        .qm span{position:absolute;left:0;right:0;top:6px;text-align:center;font:400 170px/1 Anton;color:${GOLD}}
        .q{font:700 56px/1.24 Inter;color:${INK};max-height:560px;overflow:hidden}
        .q .w{display:inline-block;margin-right:.24em}
        .q .h{background:linear-gradient(${GOLD},${GOLD}) no-repeat 0 88%;background-size:0% 40%}
        .who{margin-top:34px;display:flex;align-items:center;font:800 38px/1.1 Montserrat;color:${INK};text-transform:uppercase;letter-spacing:.04em}
        .who i{display:inline-block;width:64px;height:9px;border-radius:5px;background:${GOLD};margin-right:20px}`,
      html: `<div class="card" id="card"><div class="qm"><span>&ldquo;</span></div><div class="q" id="q">${words.map((w) => `<span class="w${hi.has(clean(w)) ? " h" : ""}">${esc(w)}</span>`).join("")}</div>${p.who ? `<div class="who" id="who"><i></i>${esc(p.who)}</div>` : ""}</div>`,
      js: `fit(document.getElementById("q"),772,560);
        tl.fromTo("#card",{opacity:0,y:70,rotation:-2},{opacity:1,y:0,rotation:0,duration:0.45,ease:"power3.out"},0);
        tl.fromTo(".q .w",{opacity:0,y:12},{opacity:1,y:0,duration:0.22,ease:"power2.out",stagger:{each:Math.min(0.05,1.0/${Math.max(1, words.length)})}},0.18);
        tl.to(".q .h",{backgroundSize:"100% 40%",duration:0.35,ease:"power2.out",stagger:0.08},Math.min(D*0.5,1.2));
        if(document.getElementById("who")) tl.fromTo("#who",{opacity:0,x:-20},{opacity:1,x:0,duration:0.3},0.5);
        tl.to("#card",{opacity:0,y:-40,duration:0.3,ease:"power2.in"},OUT);`,
    };
  },

  // ------------------------------------------------------------------ RECEIPT CARD: the source block ("receipts") over blurred A-roll
  "receipt-card"(p, ctx) {
    const Y = ctx.anchorY, words = String(p.headline || "").split(/\s+/).filter(Boolean), hi = hiSet(p.highlight);
    return {
      dur: 3.4, hit: 0, nocap: true, blurBehind: true,
      sfx: [{ id: "sfx-rami-paper", t: 0.0 }, { id: "sfx-mg-mg_switch", t: 1.0 }],
      css: `.card{position:absolute;left:90px;width:900px;top:${Y - 330}px;box-sizing:border-box;padding:44px 52px 40px;background:#fff;border-radius:26px;box-shadow:0 26px 80px rgba(0,0,0,.55)}
        .hd{display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding-bottom:22px;border-bottom:3px solid #E5E7EB}
        .pub{font:800 40px/1.1 Montserrat;color:${INK};text-transform:uppercase;letter-spacing:.03em;white-space:nowrap}
        .dt{font:500 32px/1.1 Inter;color:#59616C;white-space:nowrap}
        .hl{font:800 60px/1.17 Inter;color:${INK};margin-top:28px;max-height:430px;overflow:hidden}
        .hl .w{display:inline-block;margin-right:.24em}
        .hl .h{background:linear-gradient(rgba(250,204,39,.85),rgba(250,204,39,.85)) no-repeat 0 82%;background-size:0% 52%}
        .ft{margin-top:30px;display:flex;align-items:center;gap:18px}
        .tag{font:800 26px/1 Montserrat;background:${GOLD};color:${INK};padding:10px 16px;border-radius:10px;letter-spacing:.08em}
        .url{font:500 30px/1.1 Inter;color:#59616C;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:620px}`,
      html: `<div class="card" id="card"><div class="hd"><div class="pub" id="pub">${esc(p.publisher || "SOURCE")}</div>${p.date ? `<div class="dt">${esc(p.date)}</div>` : ""}</div>
        <div class="hl" id="hl">${words.map((w) => `<span class="w${hi.has(clean(w)) ? " h" : ""}">${esc(w)}</span>`).join("")}</div>
        <div class="ft"><div class="tag">SOURCE</div>${p.url ? `<div class="url">${esc(p.url)}</div>` : ""}</div></div>`,
      js: `fit(document.getElementById("pub"),${p.date ? 520 : 790}); fit(document.getElementById("hl"),796,430);
        tl.fromTo("#card",{opacity:0,y:90,rotation:3,scale:0.94},{opacity:1,y:0,rotation:-1.5,scale:1,duration:0.48,ease:"back.out(1.4)"},0);
        tl.to(".hl .h",{backgroundSize:"100% 52%",duration:0.4,ease:"power2.inOut",stagger:0.07},1.0);
        tl.to("#card",{rotation:-1,duration:Math.max(0.2,OUT-0.5),ease:"sine.inOut"},0.5);
        tl.to("#card",{opacity:0,y:-50,duration:0.3,ease:"power2.in"},OUT);`,
    };
  },

  // ------------------------------------------------------------------ PHOTO POP: a real photo, framed, with its credit
  "photo-pop"(p, ctx) {
    if (!p.src || !existsSync(p.src)) throw new Error(`photo-pop: props.src must be an existing image (${p.src})`);
    const pip = ctx.layout === "pip", w = p.width ?? (pip ? 470 : 780), ar = p.aspect ?? 4 / 3, h = Math.round(w / ar);
    const left = pip ? 80 : (1080 - w) / 2 - 18, top = pip ? 300 : Math.min(ctx.anchorY - h / 2 - 60, 1150 - h);
    const a = { src: p.src, name: "photo" + extname(p.src).toLowerCase() };
    return {
      dur: 2.8, hit: 0, nocap: false, assets: [a],
      sfx: [{ id: "sfx-ghost-send-swoosh", t: 0.0 }],
      css: `.fr{position:absolute;left:${left}px;top:${top}px;width:${w}px;padding:18px 18px ${p.caption ? 86 : 18}px;background:#fff;border-radius:10px;box-shadow:0 20px 60px rgba(0,0,0,.55)}
        .ph{width:${w}px;height:${h}px;overflow:hidden;background:#222}
        .ph img{width:100%;height:100%;object-fit:cover;display:block}
        .cap{position:absolute;left:18px;right:18px;bottom:18px;font:700 52px/1.1 Inter;color:${INK};text-align:center;white-space:nowrap;overflow:hidden}
        .cr{position:absolute;left:${left}px;width:${w + 36}px;top:${top + h + (p.caption ? 104 : 36) + 14}px;text-align:right;font:500 ${pip ? 24 : 28}px/1.2 Inter;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.95),0 0 2px #000}`,
      html: `<div class="fr" id="fr"><div class="ph"><img id="img" src="${a.name}"/></div>${p.caption ? `<div class="cap" id="cap">${esc(p.caption)}</div>` : ""}</div>${p.credit ? `<div class="cr" id="cr">${esc(p.credit)}</div>` : ""}`,
      js: `const cp=document.getElementById("cap"); if(cp) fit(cp,${w - 20});
        tl.fromTo("#fr",{opacity:0,scale:0.55,rotation:-11},{opacity:1,scale:1,rotation:-3,duration:0.42,ease:"back.out(1.7)"},0);
        tl.fromTo("#img",{scale:1},{scale:1.06,duration:D,ease:"none"},0);
        if(document.getElementById("cr")) tl.fromTo("#cr",{opacity:0},{opacity:1,duration:0.3},0.35);
        tl.to("#fr",{opacity:0,scale:0.9,rotation:2,duration:0.28,ease:"power2.in"},OUT); if(document.getElementById("cr")) tl.to("#cr",{opacity:0,duration:0.2},OUT);`,
    };
  },

  // ------------------------------------------------------------------ MAP FLY-TO: real geography, country -> city, names + pin + flag
  "map-flyto"(p) {
    const c = country(p.country || "Israel");
    if (!c.feature) throw new Error(`map-flyto: no country '${p.country}' in countries.geojson`);
    const ll = p.cityLonLat || (p.city ? PLACES[String(p.city).toLowerCase()] : null);
    if (p.city && !ll) throw new Error(`map-flyto: no coordinates for '${p.city}' - pass props.cityLonLat [lon, lat]`);
    const f = p.flag === false || c.iso === "ps" ? null : flagAsset(c.iso);
    const m = mapSvg(c.feature, ll, p);
    const dur = ll ? 4.6 : 3.0;
    return {
      dur, hit: 0, nocap: true, layout: "full", alpha: false, assets: f ? [f] : [],
      sfx: [{ id: "sfx-ghost-whoosh-cine", t: 0.0 }, { id: "sfx-mg-mg_pop", t: 1.05 }].concat(ll ? [{ id: "sfx-ghost-whoosh-cine", t: 2.05 }, { id: "sfx-mg-mg_pop", t: 3.05 }] : []),
      css: `.bg{position:absolute;inset:0;background:#040c14}
        svg{position:absolute;left:0;top:0}
        .vig{position:absolute;inset:0;background:radial-gradient(ellipse 760px 1150px at 540px 880px,rgba(0,0,0,0) 55%,rgba(2,6,10,.75) 100%)}
        .cl{position:absolute;left:70px;width:940px;text-align:center}
        .cl span{display:inline-flex;align-items:center;gap:22px;font:900 84px/1 Montserrat;color:#fff;text-transform:uppercase;letter-spacing:.05em;white-space:nowrap;text-shadow:0 5px 20px rgba(0,0,0,.95)}
        .cl img{width:96px;height:72px;border-radius:10px;border:4px solid #fff;object-fit:cover;box-shadow:0 4px 14px rgba(0,0,0,.6)}
        .pin{position:absolute;width:92px;height:126px;left:${540 - 46}px;top:${m.fy - 122}px;transform-origin:50% 100%}
        .ring{position:absolute;left:${540 - 60}px;top:${m.fy - 60}px;width:120px;height:120px;border-radius:50%;border:5px solid ${GOLD};box-sizing:border-box;opacity:0}
        .ct{position:absolute;left:90px;width:870px;top:${m.fy + 44}px;text-align:center}
        .ct span{font:900 88px/1 Montserrat;color:${GOLD};text-transform:uppercase;letter-spacing:.04em;white-space:nowrap;display:inline-block;padding:14px 30px 12px;border-radius:18px;background:rgba(6,12,20,.82);box-shadow:0 8px 30px rgba(0,0,0,.5)}`,
      html: `<div class="bg"></div>${m.svg}<div class="vig"></div>
        <div class="cl" id="cl" style="top:${m.labelY}px"><span id="cls">${f ? `<img src="${f.name}"/>` : ""}${esc(p.countryLabel ?? c.name)}</span></div>
        ${ll ? `<div class="ring" id="ring"></div><svg class="pin" id="pin" viewBox="0 0 64 88" width="92" height="126"><path d="M32 86C32 86 4 52 4 31a28 28 0 0 1 56 0c0 21-28 55-28 55z" fill="${GOLD}" stroke="#0B0F14" stroke-width="4"/><circle cx="32" cy="31" r="10" fill="#0B0F14"/></svg>
        <div class="ct"><span id="cts">${esc(p.cityLabel ?? p.city)}</span></div>` : ""}`,
      js: `fit(document.getElementById("cls"),900); const ct=document.getElementById("cts"); if(ct) fit(ct,810);
        const V=${J(m.views)}, G=document.getElementById("cam"), FY=${m.fy}, KX=${m.kx}, U=${m.U};
        // camera = (lon, lat, log width): zoom in log space so the fly never lurches; one tween drives it (seek-safe)
        const cam={t:0}; const ease=gsap.parseEase("power3.inOut"), ease2=gsap.parseEase("power2.inOut");
        const lerp=(a,b,k)=>a+(b-a)*k;
        function view(t){ const seg=V.seg; for(const s of seg){ if(t<=s[1]){ const k=t<=s[0]?0:(s[3]==="e2"?ease2:ease)((t-s[0])/(s[1]-s[0]));
              const A=V.v[s[2]], B=V.v[s[2]+1]; return [lerp(A[0],B[0],k),lerp(A[1],B[1],k),Math.exp(lerp(Math.log(A[2]),Math.log(B[2]),k))]; } }
            const L=V.v[V.v.length-1]; return [L[0],L[1],L[2]*Math.pow(0.97,(t-seg[seg.length-1][1]))]; }
        function draw(){ const [lon,lat,w]=view(cam.t); const s=1080/(w*KX*U); const px=(lon-V.lon0)*KX*U, py=-(lat-V.lat0)*U;
          G.setAttribute("transform","translate("+(540-px*s).toFixed(2)+" "+(FY-py*s).toFixed(2)+") scale("+s.toFixed(5)+")"); }
        tl.to(cam,{t:D,duration:D,ease:"none",onUpdate:draw},0); draw();
        tl.fromTo("#hl",{opacity:0},{opacity:1,duration:0.25,ease:"power2.out"},0.92);
        tl.fromTo("#cls",{opacity:0,scale:0.7,y:20},{opacity:1,scale:1,y:0,duration:0.3,ease:"back.out(2)"},1.05);
        ${ll ? `tl.to("#cls",{opacity:0,y:-24,duration:0.26,ease:"power2.in"},2.0);
        tl.to("#hl",{attr:{fill:"rgba(250,204,39,.16)"},duration:0.6,ease:"power1.inOut"},2.1);
        tl.fromTo("#pin",{opacity:0,y:-160,scale:0.6},{opacity:1,y:0,scale:1,duration:0.42,ease:"bounce.out"},3.0);
        tl.fromTo("#ring",{opacity:0.9,scale:0.2},{opacity:0,scale:2.2,duration:0.7,ease:"power2.out",immediateRender:false},3.34);
        tl.fromTo("#cts",{opacity:0,scale:0.7,y:20},{opacity:1,scale:1,y:0,duration:0.32,ease:"back.out(2)"},3.12);` : ""}`,
    };
  },

  // ------------------------------------------------------------------ CUSTOM: your own composition body (html/css/js) on the same page
  custom(p) {
    if (!p.html) throw new Error("custom: props.html (+ css, js using tl/D/OUT) or engine:\"remotion\" with props.composition");
    return { dur: p.dur ?? 3, hit: 0, nocap: !!p.nocap, css: p.css || "", html: p.html, js: p.js || "", assets: p.assets || [] };
  },
};

export const KINDS = Object.keys(COMPONENTS);

function fmt(v, dec) { return Number(v).toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec }); }
function clean(w) { return String(w).toLowerCase().replace(/[^\p{L}\p{N}']/gu, ""); }
function hiSet(h) { return new Set(String(h || "").split(/\s+/).map(clean).filter(Boolean)); }

// --------------------------------------------------------------------------------------------- map geometry
function bboxOf(feature) {
  let a = [180, 90, -180, -90];
  const g = feature.geometry, polys = g.type === "Polygon" ? [g.coordinates] : g.coordinates;
  for (const poly of polys) for (const [x, y] of poly[0]) { a = [Math.min(a[0], x), Math.min(a[1], y), Math.max(a[2], x), Math.max(a[3], y)]; }
  return a;
}
function mapSvg(feature, ll, p) {
  const [x0, y0, x1, y1] = bboxOf(feature), cLon = p.centerLonLat?.[0] ?? (x0 + x1) / 2, cLat = p.centerLonLat?.[1] ?? (y0 + y1) / 2;
  const kx = Math.cos((cLat * Math.PI) / 180), U = 100, FY = p.focusY ?? 720;
  const ew = (x1 - x0) * kx, eh = y1 - y0;
  const sFit = Math.min(700 / ew, 860 / eh);                         // country fills ~700 x 860 px at the landing view (label fits under it)
  const wCountry = 1080 / sFit / kx;                                  // view width in degrees of longitude
  const wWide = Math.max(wCountry * 7, 24), wCity = p.cityWidthDeg ?? Math.max(0.9, wCountry * 0.42);
  const v = [[cLon, cLat, wWide], [cLon, cLat, wCountry]];
  const seg = [[0.15, 1.0, 0, "e3"]];
  if (ll) { v.push([ll[0], ll[1], wCity]); seg.push([2.05, 2.95, 1, "e2"]); }
  // region drawn: everything visible in the wide view
  const half = (wWide * 1.25) / 2, R = [cLon - half, cLat - half * 2.1, cLon + half, cLat + half * 2.1];
  const P = (lon, lat) => [((lon - cLon) * kx * U).toFixed(1), (-(lat - cLat) * U).toFixed(1)];
  const inR = (poly) => poly[0].some(([x, y]) => x >= R[0] && x <= R[2] && y >= R[1] && y <= R[3]);
  const path = (poly) => poly.map((ring) => "M" + ring.map(([x, y]) => P(x, y).join(" ")).join("L") + "Z").join("");
  let land = "", hl = "";
  for (const f of geo()) {
    const g = f.geometry; if (!g) continue;
    const polys = g.type === "Polygon" ? [g.coordinates] : g.type === "MultiPolygon" ? g.coordinates : [];
    const d = polys.filter(inR).map(path).join("");
    if (!d) continue;
    land += `<path d="${d}"/>`;
    if (f === feature) hl = d;
  }
  const svg = `<svg width="1080" height="1920" viewBox="0 0 1080 1920"><g id="cam">
    <g fill="rgb(40,52,64)" stroke="rgb(128,144,160)" stroke-width="2.2" vector-effect="non-scaling-stroke" stroke-linejoin="round">${land.replace(/<path /g, '<path vector-effect="non-scaling-stroke" ')}</g>
    <path id="hl" d="${hl}" fill="rgba(250,204,39,.72)" stroke="${GOLD}" stroke-width="6" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></g></svg>`;
  // the country label sits under the country at the landing view (or above it when there is no room)
  const sC = 1080 / (wCountry * kx * U), below = FY + (eh / 2) * U * sC + 50;
  const labelY = Math.round(below < 1290 ? below : FY - (eh / 2) * U * sC - 140);
  return { svg, fy: FY, kx: +kx.toFixed(6), U, labelY, views: { v, seg, lon0: cLon, lat0: cLat } };
}

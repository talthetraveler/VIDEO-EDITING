import React, { useEffect, useState } from "react";
import { AbsoluteFill, Img, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from "remotion";

// Paper-cut motion graphics for the long-form series (Tal, Oct 24: "you can do paper cut
// animations ... We've got to animate everything"; no Polaroids). Everything moves on threes
// (10 fps) so it reads as hand-moved cutouts, and the edges boil between two torn shapes.
// Colour code, whole series: red = problem, green = win or money, blue = idea, yellow = key word.

export type Point = { name: string; lon: number; lat: number; at: number; hide?: boolean; side?: "l" | "r" };
export type GfxProps = {
  kind: "name" | "place" | "pop" | "trade" | "sting" | "card" | "map" | "stamp";
  dur: number;
  text?: string;
  sub?: string;
  x?: number;
  y?: number;
  color?: "white" | "red" | "green" | "blue" | "yellow" | "kraft";
  size?: number;
  rot?: number;
  gave?: string;
  got?: string;
  // map
  image?: string;
  box?: [number, number, number, number]; // lon0, lon1, lat0, lat1 of the image
  points?: Point[];
  route?: [number, number][][]; // legs, each a list of lon,lat
  legs?: [number, number][]; // start and end frame of each leg
  from?: [number, number, number]; // camera lon, lat, zoom
  to?: [number, number, number];
};

const PAPER = { white: "#F4EDE0", red: "#D8402F", green: "#3C9A5F", blue: "#3A6EA5", yellow: "#F2C230", kraft: "#C9A36B" };
const INK = { white: "#15120E", red: "#FFF6E9", green: "#FFF6E9", blue: "#FFF6E9", yellow: "#15120E", kraft: "#15120E" };

const seeded = (start: number) => {
  let s = start;
  return () => {
    s = (s * 1664525 + 1013904223) % 4294967296;
    return s / 4294967296;
  };
};

function torn(w: number, h: number, seed: number, rough = 7, step = 16) {
  const r = seeded(seed * 7919 + 13);
  const pts: [number, number][] = [];
  const j = () => (r() - 0.5) * rough * 2;
  for (let x = 0; x < w; x += step * (0.6 + r())) pts.push([x, j()]);
  for (let y = 0; y < h; y += step * (0.6 + r())) pts.push([w + j(), y]);
  for (let x = w; x > 0; x -= step * (0.6 + r())) pts.push([x, h + j()]);
  for (let y = h; y > 0; y -= step * (0.6 + r())) pts.push([j(), y]);
  return "M" + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join("L") + "Z";
}

const FontLoader: React.FC = () => {
  const [h] = useState(() => delayRender("font"));
  useEffect(() => {
    const f = new FontFace("BarlowBI", `url(${staticFile("BarlowCondensed-BlackItalic.ttf")})`);
    f.load().then((x) => {
      document.fonts.add(x);
      continueRender(h);
    });
  }, [h]);
  return null;
};

const Sheet: React.FC<{
  w: number; h: number; color: keyof typeof PAPER; seed: number; frame: number;
  style?: React.CSSProperties; children?: React.ReactNode;
}> = ({ w, h, color, seed, frame, style, children }) => {
  const boil = Math.floor(frame / 6) % 2;
  const d = torn(w, h, seed + boil);
  const id = `g${seed}`;
  return (
    <div style={{ position: "absolute", width: w, height: h, ...style }}>
      <svg width={w + 40} height={h + 40} viewBox={`-20 -20 ${w + 40} ${h + 40}`}
        style={{ position: "absolute", left: -20, top: -20, overflow: "visible" }}>
        <defs>
          <filter id={id} x="-5%" y="-5%" width="110%" height="110%">
            <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} result="n" />
            <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.10 0" result="t" />
            <feComposite in="t" in2="SourceGraphic" operator="in" result="t2" />
            <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="t2" /></feMerge>
          </filter>
        </defs>
        <path d={d} fill="rgba(0,0,0,.45)" transform="translate(7 9)" />
        <path d={d} fill={PAPER[color]} stroke="rgba(255,255,255,.55)" strokeWidth={2.5} filter={`url(#${id})`} />
      </svg>
      <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center" }}>{children}</div>
    </div>
  );
};

const Word: React.FC<{ size: number; color: string; children: React.ReactNode; style?: React.CSSProperties }> = ({ size, color, children, style }) => (
  <div style={{ fontFamily: "BarlowBI", fontSize: size, lineHeight: 1, color, letterSpacing: 1, whiteSpace: "nowrap", ...style }}>{children}</div>
);

const widthOf = (t: string, size: number) => t.length * size * 0.47;

// in and out on threes: a cutout pushed on by hand, with a small overshoot
function move(frame: number, dur: number, len = 9) {
  const f = Math.floor(frame / 3) * 3;
  const out = dur - len;
  return interpolate(f, [0, len * 0.66, len, out, dur], [1, -0.08, 0, 0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
}

const NameTag: React.FC<GfxProps & { frame: number }> = ({ text = "", x = 160, y = 760, frame, dur, rot = -2, color = "white" }) => {
  const size = 64;
  const w = widthOf(text, size) + 70;
  const h = 92;
  const p = move(frame, dur);
  return (
    <Sheet w={w} h={h} color={color} seed={text.length * 11 + 3} frame={frame}
      style={{ left: x, top: y + p * 340, rotate: `${rot + p * 8}deg` }}>
      <Word size={size} color={INK[color]}>{text}</Word>
      <div style={{ position: "absolute", left: 26, top: -14, width: 90, height: 28, background: "rgba(242,194,48,.85)", rotate: "-4deg" }} />
    </Sheet>
  );
};

const Place: React.FC<GfxProps & { frame: number }> = ({ text = "", sub, x = 90, y = 80, frame, dur }) => {
  const size = 88;
  const w = Math.max(widthOf(text, size), widthOf(sub ?? "", 40)) + 90;
  const p = move(frame, dur);
  return (
    <div style={{ position: "absolute", left: x - p * 900, top: y, rotate: `${-1.5 + p * 4}deg` }}>
      <Sheet w={w} h={112} color="kraft" seed={text.length * 17 + 5} frame={frame} style={{ left: 0, top: 0 }}>
        <Word size={size} color="#15120E">{text}</Word>
      </Sheet>
      {sub ? (
        <Sheet w={widthOf(sub, 40) + 50} h={58} color="white" seed={sub.length * 13 + 9} frame={frame + 2} style={{ left: 34, top: 100, rotate: "1.5deg" }}>
          <Word size={40} color="#15120E">{sub}</Word>
        </Sheet>
      ) : null}
    </div>
  );
};

const Pop: React.FC<GfxProps & { frame: number }> = ({ text = "", sub, x = 960, y = 540, frame, dur, color = "yellow", size = 150, rot = -3 }) => {
  const w = widthOf(text, size) + 90;
  const h = size * 1.28;
  const f = Math.floor(frame / 3) * 3;
  const s = interpolate(f, [0, 3, 6, 9], [1.9, 0.92, 1.03, 1], { extrapolateRight: "clamp" });
  const o = interpolate(f, [dur - 9, dur - 3], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: x - w / 2, top: y - h / 2, scale: String(s), opacity: o, rotate: `${rot}deg` }}>
      <Sheet w={w} h={h} color={color} seed={text.length * 19 + 7} frame={frame} style={{ left: 0, top: 0 }}>
        <Word size={size} color={INK[color]}>{text}</Word>
      </Sheet>
      {sub ? (
        <Sheet w={widthOf(sub, 46) + 50} h={66} color="white" seed={sub.length * 23 + 2} frame={frame + 2} style={{ left: w * 0.12, top: h - 14, rotate: "2deg" }}>
          <Word size={46} color="#15120E">{sub}</Word>
        </Sheet>
      ) : null}
    </div>
  );
};

// a rubber stamp slam for a NO or a YES, no paper behind it
const Stamp: React.FC<GfxProps & { frame: number }> = ({ text = "NO", x = 960, y = 540, frame, dur, color = "red", size = 220, rot = -9 }) => {
  const f = Math.floor(frame / 3) * 3;
  const s = interpolate(f, [0, 3, 6], [2.4, 0.94, 1], { extrapolateRight: "clamp" });
  const o = interpolate(f, [dur - 6, dur - 3], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const c = PAPER[color];
  return (
    <div style={{
      position: "absolute", left: x, top: y, translate: "-50% -50%", scale: String(s), rotate: `${rot}deg`, opacity: o,
      border: `14px solid ${c}`, borderRadius: 18, padding: "6px 34px", filter: "drop-shadow(0 6px 10px rgba(0,0,0,.55))",
    }}>
      <Word size={size} color={c}>{text}</Word>
    </div>
  );
};

const Trade: React.FC<GfxProps & { frame: number }> = ({ gave = "", got = "", frame, dur }) => {
  const a = move(frame, dur);
  const b = move(Math.max(0, frame - 12), dur - 12);
  const f = Math.floor(frame / 3) * 3;
  const arrow = interpolate(f, [9, 18], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <>
      <div style={{ position: "absolute", left: 210 - a * 900, top: 300, rotate: "-3deg" }}>
        <Sheet w={620} h={420} color="white" seed={21} frame={frame} style={{ left: 0, top: 0 }}>
          <div style={{ textAlign: "center" }}>
            <Word size={64} color="#D8402F">GAVE</Word>
            <Word size={128} color="#15120E" style={{ marginTop: 14 }}>{gave}</Word>
          </div>
        </Sheet>
      </div>
      <div style={{ position: "absolute", left: 1090 + b * 900, top: 330, rotate: "2.5deg" }}>
        <Sheet w={620} h={420} color="green" seed={37} frame={frame} style={{ left: 0, top: 0 }}>
          <div style={{ textAlign: "center" }}>
            <Word size={64} color="#FFF6E9">GOT</Word>
            <Word size={128} color="#FFF6E9" style={{ marginTop: 14 }}>{got}</Word>
          </div>
        </Sheet>
      </div>
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0, opacity: arrow * (1 - a) }}>
        <path d="M842 520 Q 960 470 1072 530" fill="none" stroke="#F2C230" strokeWidth={14} strokeLinecap="round" strokeDasharray="4 26" />
        <path d="M1046 492 L1082 534 L1034 548 Z" fill="#F2C230" />
      </svg>
    </>
  );
};

// layered paper dunes, a sun and a small train: 2 s, same every episode bar the place
const Sting: React.FC<GfxProps & { frame: number }> = ({ text = "MAURITANIA", frame, dur }) => {
  const f = Math.floor(frame / 3) * 3;
  const up = (d: number) => interpolate(f, [d, d + 12], [420, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const dune = (top: number, amp: number, seed: number, color: string, lift: number) => {
    const r = seeded(seed);
    const pts: string[] = [];
    for (let x = -60; x <= 2000; x += 60) pts.push(`${x} ${top + Math.sin(x / 300 + seed) * amp + (r() - 0.5) * 7}`);
    return <path d={`M-60 1100L${pts.join("L")}L2000 1100Z`} fill={color} stroke="rgba(0,0,0,.25)" strokeWidth={3} transform={`translate(0 ${lift})`} />;
  };
  const trainX = interpolate(f, [0, dur], [1980, 980]);
  const tt = move(frame, dur + 30);
  return (
    <AbsoluteFill style={{ background: "#E9A34B" }}>
      <svg width={1920} height={1080} style={{ position: "absolute" }}>
        <circle cx={1370} cy={330 + up(0) * 0.3} r={150} fill="#FBE3A6" />
        <g transform={`translate(${trainX} ${590 + up(3)})`}>
          {Array.from({ length: 16 }).map((_, i) => <rect key={i} x={i * 74} y={0} width={66} height={36} fill="#2A1B12" />)}
          <rect x={-58} y={-10} width={52} height={46} fill="#2A1B12" />
        </g>
        {dune(600, 45, 3, "#D98A3C", up(0))}
        {dune(700, 60, 5, "#B86A2C", up(3))}
        {dune(830, 50, 8, "#8C4B20", up(6))}
        {dune(950, 40, 11, "#5A2E17", up(9))}
      </svg>
      <div style={{ position: "absolute", left: 960 - 760, top: 150 - tt * 700, rotate: "-1.5deg" }}>
        <Sheet w={1520} h={150} color="white" seed={41} frame={frame} style={{ left: 0, top: 0 }}>
          <Word size={112} color="#15120E">TRAVELING AROUND THE WORLD</Word>
        </Sheet>
      </div>
      <div style={{ position: "absolute", left: 960 - 370, top: 300 - tt * 900, rotate: "1deg" }}>
        <Sheet w={740} h={136} color="yellow" seed={43} frame={frame} style={{ left: 0, top: 0 }}>
          <Word size={104} color="#15120E">WITH NO MONEY</Word>
        </Sheet>
      </div>
      <div style={{ position: "absolute", left: 960 - 300, top: 800 + up(12), rotate: "-1deg" }}>
        <Sheet w={600} h={120} color="kraft" seed={47} frame={frame} style={{ left: 0, top: 0 }}>
          <Word size={92} color="#15120E">{text}</Word>
        </Sheet>
      </div>
    </AbsoluteFill>
  );
};

const Card: React.FC<GfxProps & { frame: number }> = ({ text = "", size = 130, frame, sub }) => {
  const words = text.split(" ");
  const f = Math.floor(frame / 3) * 3;
  return (
    <AbsoluteFill style={{ background: "#000", alignItems: "center", justifyContent: "center" }}>
      <div style={{ display: "flex", gap: size * 0.28 }}>
        {words.map((w, i) => (
          <Word key={i} size={size} color="#fff" style={{ opacity: f >= i * 9 ? 1 : 0, fontStyle: "normal" }}>{w}</Word>
        ))}
      </div>
      {sub ? <Word size={size * 0.42} color="#fff" style={{ marginTop: 30, opacity: 0.8 }}>{sub}</Word> : null}
    </AbsoluteFill>
  );
};

const MapMove: React.FC<GfxProps & { frame: number }> = (p) => {
  const { image = "", box = [0, 1, 0, 1], points = [], route = [], legs = [], from = [0, 0, 1], to = [0, 0, 1], frame, dur } = p;
  const [lon0, lon1, lat0, lat1] = box;
  const W = 3400; // the map image is laid out at this width
  const H = W * (lat1 - lat0) / (lon1 - lon0);
  const px = (lon: number, lat: number): [number, number] => [(lon - lon0) / (lon1 - lon0) * W, (lat1 - lat) / (lat1 - lat0) * H];
  const e = interpolate(frame, [0, dur - 8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: (t) => t * t * (3 - 2 * t) });
  const lon = from[0] + (to[0] - from[0]) * e;
  const lat = from[1] + (to[1] - from[1]) * e;
  const z = from[2] * Math.pow(to[2] / from[2], e);
  const [cx, cy] = px(lon, lat);
  const f = Math.floor(frame / 2) * 2;
  return (
    <AbsoluteFill style={{ background: "#0b0d10", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: 960 - cx * z, top: 540 - cy * z, width: W, height: H, transformOrigin: "0 0", scale: String(z) }}>
        <Img src={staticFile(image)} style={{ width: W, height: H, filter: "saturate(.7) brightness(.62) contrast(1.15) sepia(.25)" }} />
        <svg width={W} height={H} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
          {route.map((leg, i) => {
            const [a, b] = legs[i] ?? [0, dur];
            const t = interpolate(f, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
            const pts = leg.map(([x, y]) => px(x, y));
            const len = pts.slice(1).reduce((s, q, k) => s + Math.hypot(q[0] - pts[k][0], q[1] - pts[k][1]), 0);
            const d = "M" + pts.map((q) => `${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join("L");
            const id = `leg${i}`;
            return (
              <g key={i}>
                <defs>
                  <mask id={id} maskUnits="userSpaceOnUse" x={-500} y={-500} width={W + 1000} height={H + 1000}>
                    <path d={d} fill="none" stroke="#fff" strokeWidth={60 / z} strokeDasharray={`${len * t} ${len}`} />
                  </mask>
                </defs>
                <path d={d} mask={`url(#${id})`} fill="none" stroke="#F2C230" strokeWidth={9 / z} strokeLinecap="round"
                  strokeLinejoin="round" strokeDasharray={`${1 / z} ${22 / z}`} />
              </g>
            );
          })}
          {points.map((q, i) => {
            if (q.hide) return null;
            const on = interpolate(f, [q.at, q.at + 4, q.at + 8], [0, 1.4, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
            const [x, y] = px(q.lon, q.lat);
            return <circle key={i} cx={x} cy={y} r={13 * on / z} fill="#D8402F" stroke="#fff" strokeWidth={4 / z} />;
          })}
        </svg>
      </div>
      {points.map((q, i) => {
        if (q.hide || f < q.at) return null;
        const [x, y] = px(q.lon, q.lat);
        const sx = 960 + (x - cx) * z;
        const sy = 540 + (y - cy) * z;
        const size = 62;
        const w = widthOf(q.name, size) + 50;
        const dx = q.side === "l" ? -w - 24 : 24;
        return (
          <div key={i} style={{ position: "absolute", left: sx + dx, top: sy - 40, rotate: "-1.5deg" }}>
            <Sheet w={w} h={80} color="white" seed={q.name.length * 7 + i} frame={frame} style={{ left: 0, top: 0 }}>
              <Word size={size} color="#15120E">{q.name}</Word>
            </Sheet>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

export const Gfx: React.FC<GfxProps> = (props) => {
  const frame = useCurrentFrame();
  const p = { ...props, frame };
  return (
    <AbsoluteFill>
      <FontLoader />
      {props.kind === "name" && <NameTag {...p} />}
      {props.kind === "place" && <Place {...p} />}
      {props.kind === "pop" && <Pop {...p} />}
      {props.kind === "stamp" && <Stamp {...p} />}
      {props.kind === "trade" && <Trade {...p} />}
      {props.kind === "sting" && <Sting {...p} />}
      {props.kind === "card" && <Card {...p} />}
      {props.kind === "map" && <MapMove {...p} />}
    </AbsoluteFill>
  );
};

// A still picture that moves like a shot: layers at different depths, one camera, drifting dust, soft ground shadow.
// Run it with scripts/parallax.py. Tal, 2027-01-02: AI pictures from Codex, animated with Remotion, camera movement and parallax.
import React from "react";
import { AbsoluteFill, Composition, Easing, Img, interpolate, random, registerRoot, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
type Layer = { src: string; depth: number; x?: number; y?: number; w?: number; shadow?: boolean };
type P = { layers: Layer[]; seconds: number; move: "push" | "pull" | "left" | "right" | "up"; amount: number; dust: boolean; label: string; [k: string]: unknown };
const Shot: React.FC<P> = ({ layers, move, amount, dust, label }) => {
  const f = useCurrentFrame(), { durationInFrames: n, width: W, height: H, fps } = useVideoConfig();
  const p = interpolate(f, [0, n - 1], [0, 1], { easing: Easing.inOut(Easing.sin) }), k = move === "pull" ? 1 - p : p;
  return <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
    {layers.map((l, i) => {
      const s = 1 + 0.04 + (move === "push" || move === "pull" ? k * amount * l.depth : 0.06 * l.depth);
      const dx = (move === "left" ? -1 : move === "right" ? 1 : 0) * (p - .5) * amount * l.depth * W * .6, dy = move === "up" ? (p - .5) * amount * l.depth * H * .4 : 0;
      const sway = Math.sin(f / fps * .9) * 2 * l.depth;
      if (i === 0) return <Img key={i} src={staticFile(l.src)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", scale: String(s), translate: `${dx}px ${dy + sway}px` }} />;
      const w = (l.w ?? .8) * W;
      return <div key={i} style={{ position: "absolute", left: (l.x ?? .5) * W - w / 2, bottom: (1 - (l.y ?? .9)) * H, width: w, scale: String(s), translate: `${dx}px ${dy + sway}px`, transformOrigin: "50% 100%" }}>
        {l.shadow && <div style={{ position: "absolute", left: "0%", right: "-4%", bottom: "2%", height: "34%", background: "radial-gradient(closest-side, rgba(16,6,0,.9), rgba(16,6,0,.55) 55%, rgba(16,6,0,0))", filter: "blur(10px)" }} />}
        <Img src={staticFile(l.src)} style={{ width: "100%", display: "block", position: "relative" }} /></div>;
    })}
    {dust && Array.from({ length: 34 }, (_, i) => {
      const z = .4 + random(`z${i}`) * 1.4, x = ((random(`x${i}`) * W + f * z * 1.3) % (W + 40)) - 20, y = random(`y${i}`) * H - f * z * .5;
      return <div key={i} style={{ position: "absolute", left: x, top: ((y % H) + H) % H, width: 5 * z, height: 5 * z, borderRadius: 9, background: "#ffe9c0", opacity: .1 + .22 * random(`o${i}`), filter: `blur(${z}px)` }} />;
    })}
    {label && <div style={{ position: "absolute", left: 44, top: 250, color: "#fff", fontFamily: "Segoe UI, Arial", fontWeight: 600, fontSize: 30, textShadow: "0 2px 8px rgba(0,0,0,.8)" }}>{label}</div>}
  </AbsoluteFill>;
};
registerRoot(() => <Composition id="Parallax" component={Shot} width={1080} height={1920} fps={30} durationInFrames={120}
  defaultProps={{ layers: [], seconds: 4, move: "push", amount: .14, dust: true, label: "Illustration" } as P}
  calculateMetadata={({ props }) => ({ durationInFrames: Math.round(props.seconds * 30), width: (props.width as number) ?? 1080, height: (props.height as number) ?? 1920 })} />);

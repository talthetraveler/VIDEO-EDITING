import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Folder,
  Sequence,
  Series,
  staticFile,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Video } from "@remotion/media";
import data from "./data.json";

type Beat = {
  start: number;
  dur: number;
  scale?: number;
  x?: number;
  y?: number;
};

const FPS = 30;
const W = 1080;
const H = 1920;
const FONT =
  "Inter, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif";

const toSrc = (src: string) => (src.startsWith("http://") || src.startsWith("https://") ? src : staticFile(src));
const source = toSrc(data.source);
const music = toSrc(data.music);

const SheetCell: React.FC<{ sec: number }> = ({ sec }) => {
  const label = `${Math.floor(sec / 60)}:${String(Math.floor(sec % 60)).padStart(2, "0")}`;
  return (
    <div
      style={{
        position: "relative",
        width: "100%",
        height: "100%",
        overflow: "hidden",
        background: "#111",
      }}
    >
      <Video
        src={source}
        trimBefore={Math.round(sec * FPS)}
        muted
        pauseWhenBuffering
        style={{
          position: "absolute",
          inset: 0,
          width: "100%",
          height: "100%",
          objectFit: "cover",
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 8,
          bottom: 8,
          padding: "4px 7px",
          borderRadius: 4,
          background: "rgba(0,0,0,0.68)",
          color: "white",
          fontFamily: FONT,
          fontSize: 23,
          fontWeight: 800,
        }}
      >
        {label}
      </div>
    </div>
  );
};

const ContactSheet: React.FC<{ page: number }> = ({ page }) => {
  const cells = Array.from({ length: 42 }, (_, i) => page * 210 + i * 5).filter(
    (sec) => sec <= 525,
  );
  return (
    <AbsoluteFill
      style={{
        background: "#050505",
        display: "grid",
        gridTemplateColumns: "repeat(7, 1fr)",
        gridTemplateRows: "repeat(6, 1fr)",
        gap: 6,
        padding: 10,
      }}
    >
      {cells.map((sec) => (
        <SheetCell key={sec} sec={sec} />
      ))}
    </AbsoluteFill>
  );
};

const BeatClip: React.FC<{ beat: Beat; isFirst: boolean; isLast: boolean }> = ({
  beat,
  isFirst,
  isLast,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const durFrames = Math.max(1, Math.round(beat.dur * fps));
  const t = frame / durFrames;
  const base = beat.scale ?? 1.08;
  const push = interpolate(t, [0, 1], [base, base + 0.07], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const flashOpacity = interpolate(frame, [0, 3, 8], [isFirst ? 0 : 0.28, 0.08, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const fadeIn = isFirst
    ? interpolate(frame, [0, 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })
    : 1;
  const fadeOut = isLast
    ? interpolate(frame, [durFrames - 18, durFrames], [1, 0], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      })
    : 1;
  return (
    <AbsoluteFill style={{ background: "#000", opacity: Math.min(fadeIn, fadeOut) }}>
      <Video
        src={source}
        trimBefore={Math.round(beat.start * fps)}
        muted
        pauseWhenBuffering
        style={{
          position: "absolute",
          width: "100%",
          height: "100%",
          objectFit: "cover",
          objectPosition: `${beat.x ?? 50}% ${beat.y ?? 50}%`,
          transform: `scale(${push})`,
          filter: "contrast(1.08) saturate(1.12) brightness(1.02)",
        }}
      />
      <AbsoluteFill style={{ background: "white", opacity: flashOpacity, mixBlendMode: "screen" }} />
    </AbsoluteFill>
  );
};

const Montage: React.FC = () => {
  const beats = data.beats as Beat[];
  const duration = data.durationSec;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Audio
        src={music}
        startFrom={0}
        endAt={Math.round(duration * FPS)}
        volume={(f) => {
          const t = f / FPS;
          if (t < 1.2) return interpolate(t, [0, 1.2], [0, 0.82]);
          if (t > duration - 2) return interpolate(t, [duration - 2, duration], [0.82, 0]);
          return 0.82;
        }}
      />
      <Series>
        {beats.map((beat, i) => (
          <Series.Sequence
            key={`${beat.start}-${i}`}
            durationInFrames={Math.max(1, Math.round(beat.dur * FPS))}
            name={`beat-${i + 1}`}
          >
            <BeatClip beat={beat} isFirst={i === 0} isLast={i === beats.length - 1} />
          </Series.Sequence>
        ))}
      </Series>
    </AbsoluteFill>
  );
};

export const DropboxDanceRegistry: React.FC = () => (
  <Folder name="Dropbox-Dance">
    <Composition id="DropboxDanceSheetA" component={() => <ContactSheet page={0} />} durationInFrames={1} fps={FPS} width={1260} height={1920} />
    <Composition id="DropboxDanceSheetB" component={() => <ContactSheet page={1} />} durationInFrames={1} fps={FPS} width={1260} height={1920} />
    <Composition id="DropboxDanceSheetC" component={() => <ContactSheet page={2} />} durationInFrames={1} fps={FPS} width={1260} height={1920} />
    <Composition
      id="DropboxDanceMontage"
      component={Montage}
      durationInFrames={Math.round(data.durationSec * FPS)}
      fps={FPS}
      width={W}
      height={H}
    />
  </Folder>
);

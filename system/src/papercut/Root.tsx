import React from "react";
import { CalculateMetadataFunction, Composition, Folder } from "remotion";
import { Gfx, GfxProps } from "./Gfx";

const fromProps: CalculateMetadataFunction<GfxProps> = ({ props }) => ({
  durationInFrames: Math.max(1, Math.round(props.dur)),
});

const defaults: GfxProps = { kind: "name", text: "MARIO", dur: 75, x: 200, y: 800 };

export const PaperRoot: React.FC = () => (
  <Folder name="PaperCut">
    <Composition id="Gfx" component={Gfx} width={1920} height={1080} fps={30}
      durationInFrames={75} defaultProps={defaults} calculateMetadata={fromProps} />
  </Folder>
);

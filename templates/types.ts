export type SceneId =
  | "s01"
  | "s02"
  | "s03"
  | "s04"
  | "s05"
  | "s06"
  | "s07"
  | "s08"
  | "s09"
  | "s10";

export type AccentTone = "emerald" | "amber" | "cyan" | "violet";

export interface SceneTiming {
  id: SceneId;
  startSec: number;
  endSec: number;
  startFrame: number;
  durationFrames: number;
  text: string;
}

export interface CaptionChunk {
  startSec: number;
  endSec: number;
  text: string;
  sceneId: string;
}

export interface TimingsData {
  fps: number;
  totalDurationSec: number;
  totalFrames: number;
  scenes: SceneTiming[];
  captions: CaptionChunk[];
}

export interface SceneProps {
  scene: SceneTiming;
  durationFrames: number;
}

import { staticFile } from "remotion";
import type { AccentTone, SceneId } from "./types";

export const COLORS = {
  bgDeep: "#070B12",
  bgMid: "#0D1524",
  bgSurface: "#111A2B",
  bgCard: "rgba(13, 21, 36, 0.86)",
  bgCardSolid: "#0E1729",
  bgTerminal: "#090E18",
  borderSubtle: "rgba(148, 163, 184, 0.16)",
  borderStrong: "rgba(248, 250, 252, 0.18)",
  emerald: "#3DDC84",
  emeraldDeep: "#22C55E",
  amber: "#F59E0B",
  amberBright: "#FBBF24",
  cyan: "#38BDF8",
  violet: "#A855F7",
  violetBright: "#C084FC",
  white: "#F8FAFC",
  slate: "#94A3B8",
  slateDim: "#64748B",
  red: "#EF4444",
} as const;

export const ACCENT_HEX: Record<AccentTone, { main: string; glow: string; soft: string }> = {
  emerald: {
    main: "#3DDC84",
    glow: "rgba(61, 220, 132, 0.28)",
    soft: "rgba(61, 220, 132, 0.14)",
  },
  amber: {
    main: "#FBBF24",
    glow: "rgba(245, 158, 11, 0.28)",
    soft: "rgba(245, 158, 11, 0.14)",
  },
  cyan: {
    main: "#38BDF8",
    glow: "rgba(56, 189, 248, 0.26)",
    soft: "rgba(56, 189, 248, 0.13)",
  },
  violet: {
    main: "#A855F7",
    glow: "rgba(168, 85, 247, 0.28)",
    soft: "rgba(168, 85, 247, 0.14)",
  },
};

export const SCENE_ACCENTS: Record<SceneId, { primary: AccentTone; secondary: AccentTone }> = {
  s01: { primary: "emerald", secondary: "cyan" },
  s02: { primary: "amber", secondary: "emerald" },
  s03: { primary: "cyan", secondary: "emerald" },
  s04: { primary: "emerald", secondary: "amber" },
  s05: { primary: "amber", secondary: "emerald" },
  s06: { primary: "cyan", secondary: "amber" },
  s07: { primary: "amber", secondary: "violet" },
  s08: { primary: "emerald", secondary: "cyan" },
  s09: { primary: "emerald", secondary: "amber" },
  s10: { primary: "amber", secondary: "emerald" },
};

export const FONTS = {
  display: '"Anton", "Archivo Black", sans-serif',
  heading: '"Archivo Black", "Anton", sans-serif',
  ui: '"Archivo", sans-serif',
  mono: '"JetBrains Mono", monospace',
} as const;

export const LAYOUT = {
  width: 1080,
  height: 1920,
  fps: 30,
  safeX: 56,
  safeWidth: 968,
  safeTop: 180,
  safeBottom: 1460,
  captionBottom: 240,
} as const;

export const FONT_FACE_CSS = `
@font-face {
  font-family: "Anton";
  src: url("${staticFile("fonts/anton-400.woff2")}") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: "Archivo";
  src: url("${staticFile("fonts/archivo-400.woff2")}") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: "Archivo";
  src: url("${staticFile("fonts/archivo-600.woff2")}") format("woff2");
  font-weight: 600;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: "Archivo Black";
  src: url("${staticFile("fonts/archivoblack-400.woff2")}") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: "JetBrains Mono";
  src: url("${staticFile("fonts/jbmono-400.woff2")}") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: block;
}
@font-face {
  font-family: "JetBrains Mono";
  src: url("${staticFile("fonts/jbmono-700.woff2")}") format("woff2");
  font-weight: 700;
  font-style: normal;
  font-display: block;
}
* {
  box-sizing: border-box;
}
`;

export function clamp01(x: number): number {
  if (x <= 0) return 0;
  if (x >= 1) return 1;
  return x;
}

export function lerp(a: number, b: number, t: number): number {
  return a + (b - a) * t;
}

export function seg(p: number, start: number, end: number): number {
  if (end <= start) return p >= end ? 1 : 0;
  return clamp01((p - start) / (end - start));
}

export function easeOutCubic(t: number): number {
  const c = clamp01(t);
  return 1 - Math.pow(1 - c, 3);
}

export function easeOutQuint(t: number): number {
  const c = clamp01(t);
  return 1 - Math.pow(1 - c, 5);
}

export function easeInOutCubic(t: number): number {
  const c = clamp01(t);
  return c < 0.5 ? 4 * c * c * c : 1 - Math.pow(-2 * c + 2, 3) / 2;
}

export function easeOutBack(t: number): number {
  const c = clamp01(t);
  const c1 = 1.70158;
  const c3 = c1 + 1;
  return 1 + c3 * Math.pow(c - 1, 3) + c1 * Math.pow(c - 1, 2);
}

export function formatK(n: number): string {
  if (n >= 1000) {
    const val = n / 1000;
    return `${val >= 10 ? val.toFixed(1) : val.toFixed(1)}k`;
  }
  return Math.round(n).toString();
}

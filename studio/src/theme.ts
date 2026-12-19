import { staticFile } from "remotion";

export type GardenSkin = "parchment" | "greenhouse" | "harvest";

export interface SkinTokens {
  name: GardenSkin;
  isDark: boolean;
  bgGradient: string;
  bgPaperDot: string;
  surface: string;
  surfaceSoft: string;
  surfaceHighlight: string;
  border: string;
  borderStrong: string;
  ink: string;
  inkMuted: string;
  inkSubtle: string;
  accentPrimary: string;   // Healthy botanical green / emerald
  accentWarm: string;      // Terracotta / honey amber
  accentDanger: string;    // Rust red / root-rot warning
  accentWater: string;     // Crisp mineral water blue
  accentGold: string;      // Brass / badge highlight
  badgeBg: string;
  badgeText: string;
  shadow: string;
}

export const SKINS: Record<GardenSkin, SkinTokens> = {
  // 1. Botanical Parchment — Daylight BBC / Fine Gardening field guide feel (matches GD-Day-Natural)
  parchment: {
    name: "parchment",
    isDark: false,
    bgGradient: "radial-gradient(ellipse at 50% 35%, #F8F4EA 0%, #EFE8D8 65%, #E4D9C4 100%)",
    bgPaperDot: "rgba(30, 58, 47, 0.045)",
    surface: "rgba(253, 250, 243, 0.94)",
    surfaceSoft: "rgba(242, 235, 220, 0.88)",
    surfaceHighlight: "rgba(255, 253, 247, 0.99)",
    border: "rgba(30, 58, 47, 0.16)",
    borderStrong: "rgba(30, 58, 47, 0.36)",
    ink: "#192E25",
    inkMuted: "#3E5449",
    inkSubtle: "#67796F",
    accentPrimary: "#2D6A4F",
    accentWarm: "#C85A32",
    accentDanger: "#B83B2A",
    accentWater: "#2B6E99",
    accentGold: "#B07D1C",
    badgeBg: "rgba(25, 46, 37, 0.92)",
    badgeText: "#F6F1E5",
    shadow: "0 18px 44px rgba(25, 46, 37, 0.12)",
  },

  // 2. Greenhouse Slate — Translucent deep botanical glass (Alpha Overlays & Indoor/Diagnostic)
  greenhouse: {
    name: "greenhouse",
    isDark: true,
    bgGradient: "radial-gradient(ellipse at 50% 38%, #1F3229 0%, #16241D 62%, #0F1A15 100%)",
    bgPaperDot: "rgba(245, 242, 234, 0.035)",
    surface: "rgba(22, 37, 30, 0.90)",
    surfaceSoft: "rgba(30, 48, 39, 0.82)",
    surfaceHighlight: "rgba(36, 58, 47, 0.96)",
    border: "rgba(216, 228, 218, 0.18)",
    borderStrong: "rgba(116, 198, 134, 0.52)",
    ink: "#F4F1E8",
    inkMuted: "#CAD6CC",
    inkSubtle: "#95A89A",
    accentPrimary: "#69C982",
    accentWarm: "#E89954",
    accentDanger: "#E36552",
    accentWater: "#5EB3E4",
    accentGold: "#E9C46A",
    badgeBg: "rgba(15, 26, 21, 0.92)",
    badgeText: "#F4F1E8",
    shadow: "0 20px 52px rgba(0, 0, 0, 0.48)",
  },

  // 3. Golden Harvest — Warm autumn/winter storage & frost zones (matches GD-Golden-Hour)
  harvest: {
    name: "harvest",
    isDark: true,
    bgGradient: "radial-gradient(ellipse at 50% 38%, #2E281E 0%, #221D15 64%, #18140F 100%)",
    bgPaperDot: "rgba(237, 224, 198, 0.035)",
    surface: "rgba(38, 33, 25, 0.92)",
    surfaceSoft: "rgba(48, 41, 31, 0.84)",
    surfaceHighlight: "rgba(60, 50, 36, 0.96)",
    border: "rgba(222, 198, 155, 0.20)",
    borderStrong: "rgba(217, 155, 56, 0.55)",
    ink: "#F4ECD9",
    inkMuted: "#CFC3AA",
    inkSubtle: "#9E917A",
    accentPrimary: "#80B970",
    accentWarm: "#D99B38",
    accentDanger: "#D96045",
    accentWater: "#6DA9C9",
    accentGold: "#E8B954",
    badgeBg: "rgba(24, 20, 15, 0.92)",
    badgeText: "#F4ECD9",
    shadow: "0 20px 52px rgba(0, 0, 0, 0.50)",
  },
};

export function getSkin(skin?: GardenSkin): SkinTokens {
  return SKINS[skin ?? "parchment"] ?? SKINS.parchment;
}

export const FONTS = {
  serif: "'GardenSerif', Georgia, 'Times New Roman', serif",
  sans: "'GardenSans', 'Segoe UI', Arial, sans-serif",
  display: "'GardenDisplay', 'Bahnschrift', 'Segoe UI', sans-serif",
  mono: "'GardenMono', Consolas, monospace",
};

export const FONT_FACE_CSS = `
@font-face {
  font-family: 'GardenSerif';
  src: url('${staticFile("fonts/georgia.ttf")}') format('truetype');
  font-weight: 400;
  font-style: normal;
}
@font-face {
  font-family: 'GardenSerif';
  src: url('${staticFile("fonts/georgiab.ttf")}') format('truetype');
  font-weight: 700;
  font-style: normal;
}
@font-face {
  font-family: 'GardenSerif';
  src: url('${staticFile("fonts/georgiai.ttf")}') format('truetype');
  font-weight: 400;
  font-style: italic;
}
@font-face {
  font-family: 'GardenSans';
  src: url('${staticFile("fonts/segoeui.ttf")}') format('truetype');
  font-weight: 400;
  font-style: normal;
}
@font-face {
  font-family: 'GardenSans';
  src: url('${staticFile("fonts/segoeuisl.ttf")}') format('truetype');
  font-weight: 600;
  font-style: normal;
}
@font-face {
  font-family: 'GardenSans';
  src: url('${staticFile("fonts/segoeuib.ttf")}') format('truetype');
  font-weight: 700;
  font-style: normal;
}
@font-face {
  font-family: 'GardenDisplay';
  src: url('${staticFile("fonts/bahnschrift.ttf")}') format('truetype');
  font-weight: 400 800;
  font-style: normal;
}
@font-face {
  font-family: 'GardenMono';
  src: url('${staticFile("fonts/consolab.ttf")}') format('truetype');
  font-weight: 700;
  font-style: normal;
}
`;

export const VIDEO_SPEC = {
  width: 1920,
  height: 1080,
  fps: 24,
  safeBottomY: 910, // Keep primary content <= y=910 so YouTube CC subtitles stay 100% clear
  marginX: 88,
  marginTop: 58,
};

/** Resolve an external file path or static public path safely for Remotion <Img> / <Video>. */
export function resolveAssetSrc(src: string): string {
  if (!src) return "";
  if (src.startsWith("http://") || src.startsWith("https://") || src.startsWith("data:") || src.startsWith("file://")) {
    return src;
  }
  return staticFile(src.replace(/^\/+/, ""));
}

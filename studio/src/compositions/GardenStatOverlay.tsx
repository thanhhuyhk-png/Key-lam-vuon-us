import React from "react";
import { AbsoluteFill, Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { FONT_FACE_CSS, FONTS, SKINS } from "../theme";
import { AlertIcon, DropIcon, LeafIcon, SunIcon } from "../components/CardChrome";

export type OverlayAccent = "green" | "warm" | "danger" | "water" | "gold";
export type OverlayPosition = "top-right" | "top-left" | "bottom-left";
export type OverlayIconKind = "leaf" | "drop" | "sun" | "alert";

export interface GardenStatOverlayProps {
  mode?: "stat" | "glossary";
  kicker: string;
  heroText: string;
  subText?: string;
  source?: string;
  // Optional animated live count-up
  countFrom?: number;
  countTo?: number;
  countPrefix?: string;
  countSuffix?: string;
  countDecimals?: number;
  accent?: OverlayAccent;
  icon?: OverlayIconKind;
  position?: OverlayPosition;
  durationSec?: number;
}

const ACCENT_HEX: Record<OverlayAccent, string> = {
  green: "#69C982",
  warm: "#E89954",
  danger: "#E86855",
  water: "#5EB3E4",
  gold: "#ECC66B",
};

const renderIcon = (icon: OverlayIconKind, color: string) => {
  switch (icon) {
    case "drop":
      return <DropIcon color={color} size={20} />;
    case "sun":
      return <SunIcon color={color} size={20} />;
    case "alert":
      return <AlertIcon color={color} size={20} />;
    default:
      return <LeafIcon color={color} size={20} />;
  }
};

/**
 * GardenStatOverlay — Transparent ProRes 4444 Alpha floating callout over live 24fps garden footage.
 * Follows strict 1-1-1 Broadcast Rule: 1 Hero metric (live count-up) + 1 crisp short line <= 38 chars.
 * Always leaves bottom 16% clear for YouTube CC subtitles.
 */
export const GardenStatOverlay: React.FC<GardenStatOverlayProps> = ({
  mode = "stat",
  kicker,
  heroText,
  subText,
  source,
  countFrom,
  countTo,
  countPrefix = "",
  countSuffix = "",
  countDecimals = 0,
  accent = "green",
  icon = "leaf",
  position = "top-right",
  durationSec = 4.2,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const totalFrames = Math.max(24, Math.round(durationSec * fps));
  const skin = SKINS.greenhouse;
  const accentColor = ACCENT_HEX[accent] ?? ACCENT_HEX.green;

  const enterSpring = spring({
    frame,
    fps,
    config: { damping: 18, stiffness: 135, mass: 0.78 },
  });

  const exitStart = Math.max(18, totalFrames - 10);
  const exitFactor = interpolate(frame, [exitStart, totalFrames], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const opacity = Math.min(1, enterSpring * 1.15) * exitFactor;
  const isRight = position === "top-right";
  const slideX = (1 - enterSpring) * (isRight ? 44 : -44) + (1 - exitFactor) * (isRight ? 26 : -26);
  const lineW = interpolate(frame, [4, 20], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.cubic),
  });

  // Animated count-up display (only when countTo is explicitly provided as a finite number and mode is not glossary)
  let displayHero = heroText;
  if (mode !== "glossary" && typeof countTo === "number" && Number.isFinite(countTo)) {
    const startVal = typeof countFrom === "number" && Number.isFinite(countFrom) ? countFrom : 0;
    const progress = interpolate(frame, [4, 28], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.out(Easing.cubic),
    });
    const current = startVal + (countTo - startVal) * progress;
    const formatted =
      countDecimals > 0 ? current.toFixed(countDecimals) : Math.round(current).toLocaleString("en-US");
    displayHero = `${countPrefix}${formatted}${countSuffix}`;
  }

  const posStyle: React.CSSProperties =
    position === "top-left"
      ? { left: 68, top: 64 }
      : position === "bottom-left"
      ? { left: 68, bottom: 186 }
      : { right: 68, top: 64 };

  const isGlossary = mode === "glossary";

  return (
    <AbsoluteFill style={{ backgroundColor: "transparent", pointerEvents: "none" }}>
      <style>{FONT_FACE_CSS}</style>
      <div
        style={{
          position: "absolute",
          ...posStyle,
          opacity,
          transform: `translateX(${slideX}px)`,
          minWidth: isGlossary ? 470 : 390,
          maxWidth: isGlossary ? 640 : 560,
          padding: isGlossary ? "22px 28px" : "20px 30px 22px 28px",
          borderRadius: 16,
          backgroundColor: "rgba(17, 29, 23, 0.88)",
          border: `1.5px solid rgba(244, 241, 232, 0.22)`,
          borderLeft: `6px solid ${accentColor}`,
          boxShadow: "0 18px 46px rgba(0, 0, 0, 0.52)",
          fontFamily: FONTS.sans,
          color: skin.ink,
        }}
      >
        {/* Top Kicker Row */}
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 10,
            marginBottom: 8,
          }}
        >
          {renderIcon(icon, accentColor)}
          <span
            style={{
              fontSize: 19,
              fontWeight: 700,
              letterSpacing: 1.9,
              textTransform: "uppercase",
              color: accentColor,
            }}
          >
            {kicker}
          </span>
        </div>

        {/* Hero Value or Term */}
        <div
          style={{
            fontFamily: isGlossary ? FONTS.serif : FONTS.display,
            fontSize: isGlossary ? 42 : 76,
            fontWeight: 700,
            lineHeight: isGlossary ? 1.15 : 0.98,
            color: "#FFFFFF",
            letterSpacing: isGlossary ? -0.3 : -1,
            fontVariantNumeric: "tabular-nums",
            textShadow: "0 3px 16px rgba(0,0,0,0.45)",
          }}
        >
          {displayHero}
        </div>

        {/* Growing Accent Divider */}
        <div
          style={{
            width: `${lineW}%`,
            height: 2.5,
            background: `linear-gradient(90deg, ${accentColor} 0%, rgba(255,255,255,0.12) 100%)`,
            marginTop: 12,
            marginBottom: subText || source ? 10 : 0,
            borderRadius: 2,
          }}
        />

        {/* Crisp 1-line explanation */}
        {subText && (
          <div
            style={{
              fontSize: isGlossary ? 25 : 26,
              fontWeight: 600,
              lineHeight: 1.32,
              color: "#E7ECE8",
            }}
          >
            {subText}
          </div>
        )}

        {source && source.trim().length > 0 && (
          <div
            style={{
              marginTop: 8,
              fontSize: 17,
              fontWeight: 600,
              color: "#9CB3A3",
              letterSpacing: 0.4,
            }}
          >
            Source: {source}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};

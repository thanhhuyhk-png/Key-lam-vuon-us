import React from "react";
import { AbsoluteFill, Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { FONT_FACE_CSS, FONTS } from "../theme";
import { LeafIcon } from "../components/CardChrome";

export interface GardenChapterBadgeProps {
  badge: string;       // e.g. "MISTAKE #1" or "PART 2"
  title: string;       // e.g. "Trapped Water & Zero Oxygen"
  subtitle?: string;   // e.g. "Why standard potting soil suffocates roots"
  accent?: "green" | "warm" | "danger" | "gold";
  durationSec?: number;
}

const ACCENTS = {
  green: "#69C982",
  warm: "#E89954",
  danger: "#E86855",
  gold: "#ECC66B",
};

/**
 * GardenChapterBadge — Transparent ProRes 4444 Alpha chapter opener anchored top-left.
 */
export const GardenChapterBadge: React.FC<GardenChapterBadgeProps> = ({
  badge,
  title,
  subtitle,
  accent = "warm",
  durationSec = 4.0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const totalFrames = Math.max(24, Math.round(durationSec * fps));
  const accentColor = ACCENTS[accent] ?? ACCENTS.warm;

  const enter = spring({
    frame,
    fps,
    config: { damping: 18, stiffness: 120, mass: 0.85 },
  });
  const exit = interpolate(frame, [totalFrames - 12, totalFrames], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const barW = interpolate(frame, [5, 24], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.cubic),
  });

  const opacity = Math.min(1, enter * 1.15) * exit;
  const x = (1 - enter) * -52 + (1 - exit) * -28;

  return (
    <AbsoluteFill style={{ backgroundColor: "transparent", pointerEvents: "none" }}>
      <style>{FONT_FACE_CSS}</style>
      <div
        style={{
          position: "absolute",
          left: 68,
          top: 58,
          opacity,
          transform: `translateX(${x}px)`,
          maxWidth: 820,
          padding: "18px 30px 20px 26px",
          borderRadius: 14,
          backgroundColor: "rgba(16, 27, 22, 0.88)",
          border: "1.5px solid rgba(244, 241, 232, 0.22)",
          borderLeft: `6px solid ${accentColor}`,
          boxShadow: "0 16px 42px rgba(0,0,0,0.48)",
          fontFamily: FONTS.sans,
        }}
      >
        <div
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: 9,
            padding: "4px 13px",
            borderRadius: 999,
            backgroundColor: "rgba(255,255,255,0.09)",
            color: accentColor,
            fontSize: 18,
            fontWeight: 700,
            letterSpacing: 2,
            textTransform: "uppercase",
            marginBottom: 8,
          }}
        >
          <LeafIcon color={accentColor} size={16} />
          <span>{badge}</span>
        </div>
        <div
          style={{
            fontFamily: FONTS.serif,
            fontSize: 42,
            fontWeight: 700,
            color: "#FFFFFF",
            lineHeight: 1.15,
            letterSpacing: -0.3,
          }}
        >
          {title}
        </div>
        <div
          style={{
            width: `${barW}%`,
            height: 2,
            background: `linear-gradient(90deg, ${accentColor} 0%, transparent 100%)`,
            marginTop: 10,
            marginBottom: subtitle ? 8 : 0,
          }}
        />
        {subtitle && (
          <div style={{ fontSize: 23, color: "#D5E0D7", fontWeight: 400, lineHeight: 1.28 }}>
            {subtitle}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};

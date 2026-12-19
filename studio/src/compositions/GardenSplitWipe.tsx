import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { FONT_FACE_CSS, FONTS, resolveAssetSrc } from "../theme";

export interface SplitSideSpec {
  image: string;          // Relative path in studio/public/ OR file:// / http URL
  badge: string;          // e.g. "AVOID · OVERWATERED"
  title: string;          // e.g. "Dense Peat Mix"
  bullets?: string[];     // Up to 2 crisp bullets shown safely above CC zone
  tone?: "bad" | "good" | "neutral";
  objectPosition?: string; // e.g. "42% center" to center subject cleanly inside its half-pane
}

export interface GardenSplitWipeProps {
  headerKicker?: string;
  headerTitle?: string;
  left: SplitSideSpec;
  right: SplitSideSpec;
  /** "side-by-side" frames each photo centered in its own half-panel (best for 2 distinct comparison shots); "overlay-wipe" reveals aligned before/after frames. */
  layout?: "side-by-side" | "overlay-wipe";
  wipeStartPct?: number;  // default 24% -> wipes smoothly to 50%
  wipeEndPct?: number;    // default 50%
  source?: string;
  durationSec?: number;
}

const TONE_COLOR = {
  bad: "#E25B47",
  good: "#59C378",
  neutral: "#E8A44C",
};

/**
 * GardenSplitWipe — Living before/after or Wrong-vs-Right full-bleed photographic wipe.
 * Keeps lower 16% clear for YouTube CC subtitles.
 */
export const GardenSplitWipe: React.FC<GardenSplitWipeProps> = ({
  headerKicker,
  headerTitle,
  left,
  right,
  layout = "side-by-side",
  wipeStartPct = 24,
  wipeEndPct = 50,
  source,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const wipePct = interpolate(frame, [6, 42], [wipeStartPct, wipeEndPct], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.inOut(Easing.cubic),
  });
  const dividerX = (wipePct / 100) * 1920;

  const zoom = interpolate(frame, [0, 144], [1.0, 1.055], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const leftEnter = spring({ frame: Math.max(0, frame - 8), fps, config: { damping: 18, stiffness: 115 } });
  const rightEnter = spring({ frame: Math.max(0, frame - 16), fps, config: { damping: 18, stiffness: 115 } });

  const leftColor = TONE_COLOR[left.tone ?? "bad"];
  const rightColor = TONE_COLOR[right.tone ?? "good"];
  const isSideBySide = layout === "side-by-side";

  return (
    <AbsoluteFill style={{ backgroundColor: "#111A15", fontFamily: FONTS.sans, overflow: "hidden" }}>
      <style>{FONT_FACE_CSS}</style>

      {/* RIGHT SIDE */}
      <div
        style={{
          position: "absolute",
          left: isSideBySide ? dividerX : 0,
          right: 0,
          top: 0,
          bottom: 0,
          overflow: "hidden",
        }}
      >
        <Img
          src={resolveAssetSrc(right.image)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            objectPosition: right.objectPosition ?? "center center",
            transform: `scale(${zoom})`,
          }}
        />
        <div
          style={{
            position: "absolute",
            inset: 0,
            background: "linear-gradient(180deg, rgba(12,20,16,0.48) 0%, transparent 32%, transparent 62%, rgba(12,20,16,0.72) 100%)",
          }}
        />
      </div>

      {/* LEFT SIDE CLIPPED BY LIVING WIPE */}
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          bottom: 0,
          width: dividerX,
          overflow: "hidden",
        }}
      >
        <div style={{ width: isSideBySide ? "100%" : 1920, height: 1080, position: "relative" }}>
          <Img
            src={resolveAssetSrc(left.image)}
            style={{
              width: "100%",
              height: "100%",
              objectFit: "cover",
              objectPosition: left.objectPosition ?? "center center",
              transform: `scale(${zoom})`,
            }}
          />
          <div
            style={{
              position: "absolute",
              inset: 0,
              background: "linear-gradient(180deg, rgba(12,20,16,0.48) 0%, transparent 32%, transparent 62%, rgba(12,20,16,0.72) 100%)",
            }}
          />
        </div>
      </div>

      {/* ANIMATED VERTICAL DIVIDER LINE & CENTER HANDLE */}
      <div
        style={{
          position: "absolute",
          left: dividerX - 2.5,
          top: 0,
          bottom: 0,
          width: 5,
          backgroundColor: "#F7F3E9",
          boxShadow: "0 0 22px rgba(0,0,0,0.65)",
        }}
      />
      <div
        style={{
          position: "absolute",
          left: dividerX - 28,
          top: 470,
          width: 56,
          height: 56,
          borderRadius: "50%",
          backgroundColor: "rgba(18, 29, 23, 0.92)",
          border: "3px solid #F7F3E9",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          boxShadow: "0 8px 26px rgba(0,0,0,0.5)",
          color: "#F7F3E9",
          fontSize: 22,
          fontWeight: 700,
        }}
      >
        ⇄
      </div>

      {/* Optional Top-Center Title Pill */}
      {headerTitle && (
        <div
          style={{
            position: "absolute",
            top: 34,
            left: "50%",
            transform: "translateX(-50%)",
            padding: "12px 30px",
            borderRadius: 999,
            backgroundColor: "rgba(16, 26, 21, 0.88)",
            border: "1.5px solid rgba(244, 241, 232, 0.25)",
            display: "flex",
            alignItems: "center",
            gap: 14,
            boxShadow: "0 12px 30px rgba(0,0,0,0.45)",
          }}
        >
          {headerKicker && (
            <span style={{ fontSize: 17, fontWeight: 700, letterSpacing: 1.8, color: "#69C982", textTransform: "uppercase" }}>
              {headerKicker}
            </span>
          )}
          <span style={{ fontFamily: FONTS.serif, fontSize: 28, fontWeight: 700, color: "#FFFFFF" }}>
            {headerTitle}
          </span>
        </div>
      )}

      {/* LEFT FLOATING LABEL CARD */}
      <div
        style={{
          position: "absolute",
          left: 56,
          top: 126,
          maxWidth: 480,
          padding: "16px 24px",
          borderRadius: 14,
          backgroundColor: "rgba(16, 24, 20, 0.88)",
          border: "1.5px solid rgba(255,255,255,0.20)",
          borderLeft: `6px solid ${leftColor}`,
          opacity: leftEnter,
          transform: `translateY(${(1 - leftEnter) * -14}px)`,
          boxShadow: "0 14px 36px rgba(0,0,0,0.46)",
        }}
      >
        <div style={{ fontSize: 18, fontWeight: 700, letterSpacing: 1.8, color: leftColor, textTransform: "uppercase" }}>
          {left.badge}
        </div>
        <div style={{ fontFamily: FONTS.serif, fontSize: 34, fontWeight: 700, color: "#FFFFFF", marginTop: 4 }}>
          {left.title}
        </div>
      </div>

      {/* RIGHT FLOATING LABEL CARD */}
      <div
        style={{
          position: "absolute",
          right: 56,
          top: 126,
          maxWidth: 480,
          padding: "16px 24px",
          borderRadius: 14,
          backgroundColor: "rgba(16, 24, 20, 0.88)",
          border: "1.5px solid rgba(255,255,255,0.20)",
          borderRight: `6px solid ${rightColor}`,
          textAlign: "right",
          opacity: rightEnter,
          transform: `translateY(${(1 - rightEnter) * -14}px)`,
          boxShadow: "0 14px 36px rgba(0,0,0,0.46)",
        }}
      >
        <div style={{ fontSize: 18, fontWeight: 700, letterSpacing: 1.8, color: rightColor, textTransform: "uppercase" }}>
          {right.badge}
        </div>
        <div style={{ fontFamily: FONTS.serif, fontSize: 34, fontWeight: 700, color: "#FFFFFF", marginTop: 4 }}>
          {right.title}
        </div>
      </div>

      {/* BOTTOM DIAGNOSTIC BULLETS (Safely anchored above y=900 for YouTube CC) */}
      {(left.bullets?.length || right.bullets?.length) && (
        <>
          {left.bullets && left.bullets.length > 0 && (
            <div
              style={{
                position: "absolute",
                left: 56,
                bottom: 182,
                maxWidth: 520,
                padding: "14px 22px",
                borderRadius: 12,
                backgroundColor: "rgba(16, 24, 20, 0.88)",
                borderLeft: `5px solid ${leftColor}`,
                color: "#F4F1E8",
                opacity: leftEnter,
              }}
            >
              {left.bullets.map((b, i) => (
                <div key={i} style={{ fontSize: 23, fontWeight: 600, lineHeight: 1.38 }}>
                  • {b}
                </div>
              ))}
            </div>
          )}
          {right.bullets && right.bullets.length > 0 && (
            <div
              style={{
                position: "absolute",
                right: 56,
                bottom: 182,
                maxWidth: 520,
                padding: "14px 22px",
                borderRadius: 12,
                backgroundColor: "rgba(16, 24, 20, 0.88)",
                borderRight: `5px solid ${rightColor}`,
                color: "#F4F1E8",
                textAlign: "right",
                opacity: rightEnter,
              }}
            >
              {right.bullets.map((b, i) => (
                <div key={i} style={{ fontSize: 23, fontWeight: 600, lineHeight: 1.38 }}>
                  {b} •
                </div>
              ))}
            </div>
          )}
        </>
      )}

      {source && (
        <div
          style={{
            position: "absolute",
            right: 56,
            bottom: 132,
            padding: "5px 14px",
            borderRadius: 8,
            backgroundColor: "rgba(16, 24, 20, 0.78)",
            color: "#C4D1C7",
            fontSize: 17,
            fontWeight: 600,
          }}
        >
          {source}
        </div>
      )}
    </AbsoluteFill>
  );
};

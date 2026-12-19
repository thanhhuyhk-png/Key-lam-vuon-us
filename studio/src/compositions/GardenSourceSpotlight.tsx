import React from "react";
import { Easing, Img, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CardChrome } from "../components/CardChrome";
import { FONTS, GardenSkin, getSkin, resolveAssetSrc } from "../theme";

export interface GardenSourceSpotlightProps {
  skin?: GardenSkin;
  kicker?: string;            // e.g. "PRIMARY EXTENSION SOURCE"
  title: string;              // e.g. "University of Florida IFAS Extension"
  subtitle?: string;
  badgeRight?: string;        // e.g. "BULLETIN ENH-824"
  source: string;             // Citation footer
  /** Optional real screenshot/scan of a .edu document or USDA map. If omitted, renders crisp editorial bulletin sheet. */
  documentImage?: string;
  focusBox?: { x: number; y: number; w: number; h: number }; // 0..1 normalized highlight region on documentImage
  // Facsimile bulletin fields (used when documentImage is not supplied)
  institution: string;        // e.g. "UF/IFAS Extension · University of Florida"
  docCode?: string;           // e.g. "Publication #EP419 · Horticulture"
  docSubtitle?: string;       // e.g. "Peer-Reviewed Extension Fact Sheet Excerpt"
  stampLabel?: string;        // e.g. "VERIFIED HORTICULTURE RECORD"
  excerptBefore?: string;     // Context text before highlighted claim
  highlightedQuote: string;   // Exact primary-source finding swept by animated amber highlighter
  excerptAfter?: string;      // Context text after highlighted claim
  // Right-panel plain-English broadcast takeaway
  takeawayLabel?: string;     // e.g. "WHAT THIS MEANS FOR YOUR PLANT"
  takeawayHeadline: string;
  takeawayPoints: string[];
  rightFooter?: string;
  durationSec?: number;
}

export const GardenSourceSpotlight: React.FC<GardenSourceSpotlightProps> = ({
  skin: skinName = "parchment",
  kicker = "UNIVERSITY EXTENSION VERIFIED",
  title,
  subtitle,
  badgeRight = ".EDU PRIMARY SOURCE",
  source,
  documentImage,
  focusBox,
  institution,
  docCode,
  docSubtitle = "Peer-Reviewed Extension Fact Sheet Excerpt",
  stampLabel = "VERIFIED HORTICULTURE RECORD",
  excerptBefore,
  highlightedQuote,
  excerptAfter,
  takeawayLabel = "PRACTICAL GARDEN TAKEAWAY",
  takeawayHeadline,
  takeawayPoints,
  rightFooter = "Always check local county Extension guidelines for your USDA Zone.",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const skin = getSkin(skinName);

  const leftEnter = spring({ frame: Math.max(0, frame - 4), fps, config: { damping: 18, stiffness: 100 } });
  const rightEnter = spring({ frame: Math.max(0, frame - 12), fps, config: { damping: 18, stiffness: 100 } });
  const highlightSweep = interpolate(frame, [14, 42], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.cubic),
  });
  const docZoom = interpolate(frame, [0, 144], [1.0, 1.045], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <CardChrome
      skin={skinName}
      kicker={kicker}
      title={title}
      subtitle={subtitle}
      badgeRight={badgeRight}
      source={source}
    >
      <div style={{ flex: 1, display: "flex", gap: 34, minHeight: 0 }}>
        {/* LEFT PANE: Primary Document or Authentic Bulletin Facsimile */}
        <div
          style={{
            flex: 1.18,
            backgroundColor: "#FAF7F0",
            color: "#1B2620",
            borderRadius: 16,
            border: `2px solid ${skin.borderStrong}`,
            boxShadow: skin.shadow,
            overflow: "hidden",
            position: "relative",
            display: "flex",
            flexDirection: "column",
            opacity: leftEnter,
            transform: `translateY(${(1 - leftEnter) * 16}px)`,
          }}
        >
          {documentImage ? (
            <div style={{ position: "relative", width: "100%", height: "100%", overflow: "hidden" }}>
              <Img
                src={resolveAssetSrc(documentImage)}
                style={{
                  width: "100%",
                  height: "100%",
                  objectFit: "cover",
                  transform: `scale(${docZoom})`,
                }}
              />
              {focusBox && (
                <div
                  style={{
                    position: "absolute",
                    left: `${focusBox.x * 100}%`,
                    top: `${focusBox.y * 100}%`,
                    width: `${focusBox.w * 100 * (highlightSweep / 100)}%`,
                    height: `${focusBox.h * 100}%`,
                    backgroundColor: "rgba(232, 153, 84, 0.30)",
                    border: "3px solid #D4652F",
                    borderRadius: 6,
                    boxShadow: "0 0 24px rgba(212, 101, 47, 0.45)",
                  }}
                />
              )}
            </div>
          ) : (
            <div
              style={{
                flex: 1,
                padding: "30px 38px",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
                backgroundImage:
                  "repeating-linear-gradient(0deg, transparent, transparent 35px, rgba(30,58,47,0.045) 36px)",
              }}
            >
              {/* Bulletin Masthead */}
              <div style={{ borderBottom: "2.5px solid #1E3A2F", paddingBottom: 14 }}>
                <div
                  style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    fontSize: 17,
                    fontWeight: 700,
                    letterSpacing: 1.5,
                    color: "#2D6A4F",
                    textTransform: "uppercase",
                  }}
                >
                  <span>{institution}</span>
                  {docCode && <span style={{ fontFamily: FONTS.mono, color: "#68786E" }}>{docCode}</span>}
                </div>
                <div style={{ fontFamily: FONTS.serif, fontSize: 22, fontStyle: "italic", color: "#4D5F55", marginTop: 4 }}>
                  {docSubtitle}
                </div>
              </div>

              {/* Excerpt Body with Animated Highlighter Brush */}
              <div
                style={{
                  fontFamily: FONTS.serif,
                  fontSize: 27,
                  lineHeight: 1.56,
                  color: "#2E3B33",
                  margin: "18px 0",
                }}
              >
                {excerptBefore && <span style={{ opacity: 0.62 }}>{excerptBefore} </span>}
                <span
                  style={{
                    fontWeight: 700,
                    color: "#15251D",
                    backgroundImage: "linear-gradient(90deg, rgba(244, 197, 88, 0.58) 0%, rgba(244, 197, 88, 0.58) 100%)",
                    backgroundRepeat: "no-repeat",
                    backgroundSize: `${highlightSweep}% 100%`,
                    padding: "2px 6px",
                    borderRadius: 4,
                    boxDecorationBreak: "clone",
                    WebkitBoxDecorationBreak: "clone",
                  }}
                >
                  “{highlightedQuote}”
                </span>
                {excerptAfter && <span style={{ opacity: 0.62 }}> {excerptAfter}</span>}
              </div>

              {/* Stamp Footer */}
              <div
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  paddingTop: 12,
                  borderTop: "1px solid rgba(30,58,47,0.18)",
                  fontSize: 17,
                  color: "#5C6D63",
                  fontFamily: FONTS.mono,
                }}
              >
                <span>{stampLabel}</span>
                <span style={{ color: "#2D6A4F", fontWeight: 700 }}>● CITED DIRECTLY</span>
              </div>
            </div>
          )}
        </div>

        {/* RIGHT PANE: Plain-English Broadcast Takeaway Card */}
        <div
          style={{
            flex: 0.92,
            backgroundColor: skin.surface,
            borderRadius: 16,
            border: `1.5px solid ${skin.border}`,
            borderTop: `6px solid ${skin.accentWarm}`,
            padding: "28px 32px",
            boxShadow: skin.shadow,
            display: "flex",
            flexDirection: "column",
            justifyContent: "space-between",
            opacity: rightEnter,
            transform: `translateX(${(1 - rightEnter) * 24}px)`,
          }}
        >
          <div>
            <div
              style={{
                display: "inline-block",
                padding: "6px 14px",
                borderRadius: 8,
                backgroundColor: skin.isDark ? "rgba(232,153,84,0.20)" : "rgba(200,90,50,0.12)",
                color: skin.accentWarm,
                fontSize: 18,
                fontWeight: 700,
                letterSpacing: 1.6,
                textTransform: "uppercase",
                marginBottom: 14,
              }}
            >
              {takeawayLabel}
            </div>
            <div
              style={{
                fontFamily: FONTS.serif,
                fontSize: 36,
                fontWeight: 700,
                color: skin.ink,
                lineHeight: 1.18,
                marginBottom: 22,
              }}
            >
              {takeawayHeadline}
            </div>

            <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
              {takeawayPoints.map((pt, i) => {
                const ptEnter = spring({
                  frame: Math.max(0, frame - 20 - i * 8),
                  fps,
                  config: { damping: 18, stiffness: 110 },
                });
                return (
                  <div
                    key={i}
                    style={{
                      display: "flex",
                      alignItems: "flex-start",
                      gap: 14,
                      opacity: ptEnter,
                      transform: `translateY(${(1 - ptEnter) * 10}px)`,
                    }}
                  >
                    <div
                      style={{
                        flexShrink: 0,
                        width: 32,
                        height: 32,
                        borderRadius: "50%",
                        backgroundColor: skin.accentPrimary,
                        color: "#FFFFFF",
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                        fontFamily: FONTS.display,
                        fontSize: 19,
                        fontWeight: 700,
                        marginTop: 2,
                      }}
                    >
                      {i + 1}
                    </div>
                    <div style={{ fontSize: 24, fontWeight: 600, color: skin.ink, lineHeight: 1.32 }}>{pt}</div>
                  </div>
                );
              })}
            </div>
          </div>

          <div
            style={{
              marginTop: 18,
              paddingTop: 12,
              borderTop: `1px solid ${skin.border}`,
              fontSize: 19,
              color: skin.inkSubtle,
              fontStyle: "italic",
              fontFamily: FONTS.serif,
            }}
          >
            {rightFooter}
          </div>
        </div>
      </div>
    </CardChrome>
  );
};

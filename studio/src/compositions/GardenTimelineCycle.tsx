import React from "react";
import { Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CardChrome } from "../components/CardChrome";
import { FONTS, GardenSkin, getSkin } from "../theme";

export interface TimelineStep {
  tag: string;            // e.g. "DAY 1", "SPRING", "STEP 1"
  heading: string;        // e.g. "Unpot & Trim Rot"
  metric?: string;        // e.g. "48 hrs callus" or "50% Perlite"
  detail: string;         // Concise actionable line
  accent?: "green" | "warm" | "danger" | "water" | "gold";
}

export interface GardenTimelineCycleProps {
  skin?: GardenSkin;
  kicker?: string;
  title: string;
  subtitle?: string;
  badgeRight?: string;
  source?: string;
  steps: TimelineStep[];  // 3 to 5 steps
  loopBackLabel?: string; // Optional cycle repeat note e.g. "Repeat flush every 3–4 months"
  durationSec?: number;
}

export const GardenTimelineCycle: React.FC<GardenTimelineCycleProps> = ({
  skin: skinName = "harvest",
  kicker = "STEP-BY-STEP PROTOCOL",
  title,
  subtitle,
  badgeRight,
  source,
  steps,
  loopBackLabel,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const skin = getSkin(skinName);

  const accentOf = (a?: TimelineStep["accent"]) => {
    if (a === "warm") return skin.accentWarm;
    if (a === "danger") return skin.accentDanger;
    if (a === "water") return skin.accentWater;
    if (a === "gold") return skin.accentGold;
    return skin.accentPrimary;
  };

  const progressLineW = interpolate(frame, [8, 18 + steps.length * 14], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.cubic),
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
      <div style={{ flex: 1, display: "flex", flexDirection: "column", justifyContent: "center" }}>
        {/* Animated Horizontal Spine + Step Number Nodes */}
        <div style={{ position: "relative", marginBottom: 26, padding: "0 40px" }}>
          <div style={{ height: 6, backgroundColor: skin.border, borderRadius: 6 }} />
          <div
            style={{
              position: "absolute",
              left: 40,
              top: 0,
              height: 6,
              width: `calc((100% - 80px) * ${progressLineW / 100})`,
              background: `linear-gradient(90deg, ${skin.accentPrimary}, ${skin.accentWarm})`,
              borderRadius: 6,
            }}
          />
        </div>

        {/* Step Cards Row */}
        <div
          style={{
            display: "grid",
            gridTemplateColumns: `repeat(${steps.length}, 1fr)`,
            gap: 20,
            alignItems: "stretch",
          }}
        >
          {steps.map((st, idx) => {
            const delay = 6 + idx * 11;
            const enter = spring({
              frame: Math.max(0, frame - delay),
              fps,
              config: { damping: 17, stiffness: 105 },
            });
            const col = accentOf(st.accent);

            return (
              <div
                key={idx}
                style={{
                  backgroundColor: skin.surface,
                  border: `1.5px solid ${skin.border}`,
                  borderTop: `7px solid ${col}`,
                  borderRadius: 16,
                  padding: "22px 22px 24px",
                  boxShadow: skin.shadow,
                  display: "flex",
                  flexDirection: "column",
                  justifyContent: "space-between",
                  opacity: enter,
                  transform: `translateY(${(1 - enter) * 22}px)`,
                }}
              >
                <div>
                  <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 14 }}>
                    <span
                      style={{
                        padding: "5px 12px",
                        borderRadius: 8,
                        backgroundColor: col,
                        color: "#FFFFFF",
                        fontFamily: FONTS.mono,
                        fontSize: 17,
                        fontWeight: 700,
                        letterSpacing: 1,
                      }}
                    >
                      {st.tag}
                    </span>
                    <span style={{ fontFamily: FONTS.display, fontSize: 32, fontWeight: 700, color: skin.borderStrong }}>
                      0{idx + 1}
                    </span>
                  </div>

                  <div
                    style={{
                      fontFamily: FONTS.serif,
                      fontSize: steps.length >= 4 ? 27 : 32,
                      fontWeight: 700,
                      color: skin.ink,
                      lineHeight: 1.18,
                      marginBottom: 12,
                    }}
                  >
                    {st.heading}
                  </div>

                  {st.metric && (
                    <div
                      style={{
                        display: "inline-block",
                        padding: "6px 14px",
                        borderRadius: 8,
                        backgroundColor: skin.surfaceSoft,
                        border: `1.5px solid ${col}88`,
                        color: col,
                        fontFamily: FONTS.display,
                        fontSize: 25,
                        fontWeight: 700,
                        marginBottom: 12,
                      }}
                    >
                      {st.metric}
                    </div>
                  )}

                  <div style={{ fontSize: 21, color: skin.inkMuted, lineHeight: 1.35 }}>{st.detail}</div>
                </div>
              </div>
            );
          })}
        </div>

        {loopBackLabel && (
          <div
            style={{
              marginTop: 26,
              alignSelf: "center",
              padding: "11px 28px",
              borderRadius: 999,
              backgroundColor: skin.surfaceSoft,
              border: `1.5px solid ${skin.accentWarm}`,
              color: skin.ink,
              fontSize: 22,
              fontWeight: 700,
              letterSpacing: 0.4,
              opacity: interpolate(frame, [28, 42], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
            }}
          >
            ↻ {loopBackLabel}
          </div>
        )}
      </div>
    </CardChrome>
  );
};

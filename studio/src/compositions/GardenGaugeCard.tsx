import React from "react";
import { Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CardChrome, DropIcon, LeafIcon, SunIcon } from "../components/CardChrome";
import { FONTS, GardenSkin, getSkin } from "../theme";

export interface ScaleMetric {
  kind: "scale";
  label: string;
  unit?: string;
  min: number;
  max: number;
  optimalMin: number;
  optimalMax: number;
  currentValue?: number;      // Optional highlighted pointer value
  currentLabel?: string;      // e.g. "6.5 pH" or "50–80°F"
  lowLabel?: string;          // e.g. "Acidic" or "Freeze <40°F"
  midLabel?: string;          // e.g. "Optimal"
  highLabel?: string;         // e.g. "Alkaline" or "Heat Stress"
  note?: string;
}

export interface DialMetric {
  kind: "dial";
  label: string;
  value: number;              // 0..max
  max: number;
  displayValue: string;       // e.g. "6–8 hrs" or "95%"
  statusLabel: string;        // e.g. "BRIGHT INDIRECT"
  accent?: "green" | "warm" | "danger" | "water" | "gold";
  note?: string;
}

export interface RatioSegment {
  label: string;
  percent: number;
  color?: "green" | "warm" | "water" | "gold" | "soil";
}

export interface RatioMetric {
  kind: "ratio";
  label: string;
  summaryValue?: string;      // e.g. "Fast-Draining Mix"
  segments: RatioSegment[];
  note?: string;
}

export interface ZoneMetric {
  kind: "zones";
  label: string;
  activeZones: number[];      // e.g. [9, 10, 11]
  indoorNote?: string;        // e.g. "All Zones Indoors"
  displayValue: string;       // e.g. "USDA Zones 9–11"
  note?: string;
}

export type GardenMetric = ScaleMetric | DialMetric | RatioMetric | ZoneMetric;

export interface GardenGaugeCardProps {
  skin?: GardenSkin;
  kicker?: string;
  title: string;
  subtitle?: string;
  badgeRight?: string;
  source?: string;
  metrics: GardenMetric[];
  takeaway?: string;
  durationSec?: number;
}

const SEG_COLORS = {
  green: "#3E8B63",
  warm: "#CF6A3E",
  water: "#3B82B6",
  gold: "#C9962C",
  soil: "#735842",
};

export const GardenGaugeCard: React.FC<GardenGaugeCardProps> = ({
  skin: skinName = "parchment",
  kicker = "GROWING PARAMETERS",
  title,
  subtitle,
  badgeRight,
  source,
  metrics,
  takeaway,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const skin = getSkin(skinName);

  const cols = metrics.length <= 2 ? metrics.length : metrics.length === 4 ? 2 : 3;
  const isSpacious = metrics.length <= 2;

  const getAccentHex = (a?: string) => {
    if (a === "warm") return skin.accentWarm;
    if (a === "danger") return skin.accentDanger;
    if (a === "water") return skin.accentWater;
    if (a === "gold") return skin.accentGold;
    return skin.accentPrimary;
  };

  const renderMetric = (m: GardenMetric, idx: number) => {
    const enter = spring({
      frame: Math.max(0, frame - 6 - idx * 8),
      fps,
      config: { damping: 18, stiffness: 105 },
    });
    const sweep = interpolate(frame, [10 + idx * 8, 36 + idx * 8], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.out(Easing.cubic),
    });

    const cardStyle: React.CSSProperties = {
      backgroundColor: skin.surface,
      border: `1.5px solid ${skin.border}`,
      borderRadius: 16,
      padding: "24px 28px",
      boxShadow: skin.shadow,
      display: "flex",
      flexDirection: "column",
      justifyContent: "space-between",
      opacity: enter,
      transform: `translateY(${(1 - enter) * 18}px)`,
      minHeight: 0,
    };

    if (m.kind === "scale") {
      const span = Math.max(0.0001, m.max - m.min);
      const optStartPct = ((m.optimalMin - m.min) / span) * 100;
      const optWidthPct = ((m.optimalMax - m.optimalMin) / span) * 100;
      const targetVal = m.currentValue ?? (m.optimalMin + m.optimalMax) / 2;
      const targetPct = ((targetVal - m.min) / span) * 100;
      const animPct = targetPct * sweep;

      return (
        <div key={idx} style={cardStyle}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 12 }}>
            <span style={{ fontSize: isSpacious ? 22 : 20, fontWeight: 700, letterSpacing: 1.4, textTransform: "uppercase", color: skin.inkMuted }}>
              {m.label}
            </span>
            <span style={{ fontFamily: FONTS.display, fontSize: isSpacious ? 48 : 40, fontWeight: 700, color: skin.accentPrimary }}>
              {m.currentLabel ?? `${m.optimalMin}–${m.optimalMax}${m.unit ?? ""}`}
            </span>
          </div>

          {/* Scale Track (vertically centered when spacious 2-card layout) */}
          <div style={{ position: "relative", margin: isSpacious ? "auto 0" : "28px 0 16px" }}>
            <div
              style={{
                height: isSpacious ? 30 : 22,
                borderRadius: 999,
                backgroundColor: skin.surfaceSoft,
                border: `1px solid ${skin.border}`,
                position: "relative",
                overflow: "hidden",
              }}
            >
              {/* Danger Low Band */}
              <div
                style={{
                  position: "absolute",
                  left: 0,
                  width: `${optStartPct}%`,
                  top: 0,
                  bottom: 0,
                  backgroundColor: skin.accentDanger,
                  opacity: 0.25,
                }}
              />
              {/* Optimal Safe Zone */}
              <div
                style={{
                  position: "absolute",
                  left: `${optStartPct}%`,
                  width: `${optWidthPct * sweep}%`,
                  top: 0,
                  bottom: 0,
                  background: `linear-gradient(90deg, ${skin.accentPrimary}, ${skin.accentPrimary}CC)`,
                  borderRadius: 999,
                }}
              />
              {/* High Band */}
              <div
                style={{
                  position: "absolute",
                  left: `${optStartPct + optWidthPct}%`,
                  right: 0,
                  top: 0,
                  bottom: 0,
                  backgroundColor: skin.accentWarm,
                  opacity: 0.25,
                }}
              />
            </div>

            {/* Animated Marker Pin */}
            <div
              style={{
                position: "absolute",
                left: `calc(${animPct}% - ${isSpacious ? 17 : 14}px)`,
                top: isSpacious ? -4 : -9,
                width: isSpacious ? 34 : 28,
                height: 40,
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
              }}
            >
              <div
                style={{
                  width: isSpacious ? 34 : 24,
                  height: isSpacious ? 34 : 24,
                  borderRadius: "50%",
                  backgroundColor: skin.surfaceHighlight,
                  border: `${isSpacious ? 5 : 4}px solid ${skin.accentPrimary}`,
                  boxShadow: "0 4px 12px rgba(0,0,0,0.28)",
                }}
              />
            </div>

            {/* Min / Optimal / Max Labels */}
            <div
              style={{
                display: "flex",
                justifyContent: "space-between",
                marginTop: isSpacious ? 22 : 14,
                fontSize: isSpacious ? 22 : 19,
                fontWeight: 600,
                color: skin.inkSubtle,
              }}
            >
              <span>{m.lowLabel ?? `${m.min}${m.unit ?? ""}`}</span>
              <span style={{ color: skin.accentPrimary, fontWeight: 700 }}>{m.midLabel ?? "OPTIMAL ZONE"}</span>
              <span>{m.highLabel ?? `${m.max}${m.unit ?? ""}`}</span>
            </div>
          </div>

          {m.note && (
            <div style={{ fontSize: isSpacious ? 24 : 22, color: skin.inkMuted, lineHeight: 1.34, borderTop: `1px solid ${skin.border}`, paddingTop: 14 }}>
              {m.note}
            </div>
          )}
        </div>
      );
    }

    if (m.kind === "dial") {
      const pct = Math.min(1, Math.max(0, m.value / Math.max(1, m.max)));
      const accent = getAccentHex(m.accent);
      const r = isSpacious ? 124 : 96;
      const svgW = isSpacious ? 330 : 260;
      const svgH = isSpacious ? 176 : 134;
      const cx = svgW / 2;
      const cy = svgH - 20;
      const circ = Math.PI * r;
      const dashOffset = circ * (1 - pct * sweep);

      return (
        <div key={idx} style={cardStyle}>
          <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between" }}>
            <span style={{ fontSize: isSpacious ? 22 : 20, fontWeight: 700, letterSpacing: 1.4, textTransform: "uppercase", color: skin.inkMuted }}>
              {m.label}
            </span>
            {m.accent === "water" ? <DropIcon color={accent} size={24} /> : m.accent === "warm" || m.accent === "gold" ? <SunIcon color={accent} size={24} /> : <LeafIcon color={accent} size={24} />}
          </div>

          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", margin: isSpacious ? "auto 0" : "2px 0 8px" }}>
            <svg width={svgW} height={svgH} viewBox={`0 0 ${svgW} ${svgH}`}>
              <path
                d={`M ${cx - r} ${cy} A ${r} ${r} 0 0 1 ${cx + r} ${cy}`}
                fill="none"
                stroke={skin.border}
                strokeWidth={isSpacious ? 22 : 16}
                strokeLinecap="round"
              />
              <path
                d={`M ${cx - r} ${cy} A ${r} ${r} 0 0 1 ${cx + r} ${cy}`}
                fill="none"
                stroke={accent}
                strokeWidth={isSpacious ? 22 : 16}
                strokeLinecap="round"
                strokeDasharray={circ}
                strokeDashoffset={dashOffset}
              />
            </svg>
            <div style={{ marginTop: isSpacious ? -74 : -54, textAlign: "center" }}>
              <div style={{ fontFamily: FONTS.display, fontSize: isSpacious ? 56 : 42, fontWeight: 700, color: skin.ink, lineHeight: 1.04 }}>
                {m.displayValue}
              </div>
              <div
                style={{
                  marginTop: 8,
                  fontSize: isSpacious ? 20 : 17,
                  fontWeight: 700,
                  letterSpacing: 1.6,
                  color: accent,
                  textTransform: "uppercase",
                }}
              >
                {m.statusLabel}
              </div>
            </div>
          </div>

          {m.note && (
            <div style={{ fontSize: isSpacious ? 24 : 21, color: skin.inkMuted, textAlign: "center", lineHeight: 1.34, borderTop: `1px solid ${skin.border}`, paddingTop: 14 }}>
              {m.note}
            </div>
          )}
        </div>
      );
    }

    if (m.kind === "ratio") {
      return (
        <div key={idx} style={cardStyle}>
          <div>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 12 }}>
              <span style={{ fontSize: 20, fontWeight: 700, letterSpacing: 1.4, textTransform: "uppercase", color: skin.inkMuted }}>
                {m.label}
              </span>
              {m.summaryValue && (
                <span style={{ fontFamily: FONTS.serif, fontSize: 24, fontWeight: 700, color: skin.accentPrimary }}>
                  {m.summaryValue}
                </span>
              )}
            </div>

            {/* Stacked Animated Ratio Bar */}
            <div
              style={{
                display: "flex",
                height: 44,
                borderRadius: 12,
                overflow: "hidden",
                marginTop: 22,
                border: `1.5px solid ${skin.border}`,
                backgroundColor: skin.surfaceSoft,
              }}
            >
              {m.segments.map((seg, sIdx) => (
                <div
                  key={sIdx}
                  style={{
                    width: `${seg.percent * sweep}%`,
                    backgroundColor: SEG_COLORS[seg.color ?? "green"] ?? skin.accentPrimary,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    color: "#FFFFFF",
                    fontFamily: FONTS.display,
                    fontSize: 23,
                    fontWeight: 700,
                    borderRight: sIdx < m.segments.length - 1 ? "2px solid rgba(255,255,255,0.4)" : undefined,
                    overflow: "hidden",
                    whiteSpace: "nowrap",
                  }}
                >
                  {seg.percent >= 14 ? `${seg.percent}%` : ""}
                </div>
              ))}
            </div>

            {/* Legend Pills */}
            <div style={{ display: "flex", flexWrap: "wrap", gap: 14, marginTop: 18 }}>
              {m.segments.map((seg, sIdx) => (
                <div key={sIdx} style={{ display: "flex", alignItems: "center", gap: 8, fontSize: 21, fontWeight: 600, color: skin.ink }}>
                  <span
                    style={{
                      width: 14,
                      height: 14,
                      borderRadius: 4,
                      backgroundColor: SEG_COLORS[seg.color ?? "green"] ?? skin.accentPrimary,
                    }}
                  />
                  <span>
                    {seg.percent}% {seg.label}
                  </span>
                </div>
              ))}
            </div>
          </div>

          {m.note && (
            <div style={{ fontSize: 21, color: skin.inkMuted, lineHeight: 1.32, borderTop: `1px solid ${skin.border}`, paddingTop: 10 }}>
              {m.note}
            </div>
          )}
        </div>
      );
    }

    // USDA Hardiness Zones strip (1..13)
    const activeSet = new Set(m.activeZones);
    return (
      <div key={idx} style={cardStyle}>
        <div>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 10 }}>
            <span style={{ fontSize: 20, fontWeight: 700, letterSpacing: 1.4, textTransform: "uppercase", color: skin.inkMuted }}>
              {m.label}
            </span>
            <span style={{ fontFamily: FONTS.display, fontSize: 34, fontWeight: 700, color: skin.accentPrimary }}>
              {m.displayValue}
            </span>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "repeat(13, 1fr)", gap: 6, marginTop: 24 }}>
            {Array.from({ length: 13 }, (_, zIdx) => {
              const z = zIdx + 1;
              const isActive = activeSet.has(z);
              const pop = spring({
                frame: Math.max(0, frame - 12 - zIdx * 2),
                fps,
                config: { damping: 16, stiffness: 140 },
              });
              return (
                <div
                  key={z}
                  style={{
                    height: 52,
                    borderRadius: 8,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    fontFamily: FONTS.display,
                    fontSize: 22,
                    fontWeight: 700,
                    backgroundColor: isActive ? skin.accentPrimary : skin.surfaceSoft,
                    color: isActive ? "#FFFFFF" : skin.inkSubtle,
                    border: `1.5px solid ${isActive ? skin.accentPrimary : skin.border}`,
                    transform: isActive ? `scale(${0.86 + pop * 0.14})` : "scale(1)",
                    opacity: isActive ? 1 : 0.65,
                  }}
                >
                  {z}
                </div>
              );
            })}
          </div>
          {m.indoorNote && (
            <div style={{ marginTop: 14, fontSize: 20, fontWeight: 700, color: skin.accentWarm }}>
              + {m.indoorNote}
            </div>
          )}
        </div>
        {m.note && (
          <div style={{ fontSize: 21, color: skin.inkMuted, lineHeight: 1.32, borderTop: `1px solid ${skin.border}`, paddingTop: 10 }}>
            {m.note}
          </div>
        )}
      </div>
    );
  };

  const takeawaySpring = spring({
    frame: Math.max(0, frame - 26),
    fps,
    config: { damping: 18, stiffness: 100 },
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
      <div
        style={{
          flex: 1,
          display: "grid",
          gridTemplateColumns: `repeat(${cols}, 1fr)`,
          gap: 24,
          minHeight: 0,
        }}
      >
        {metrics.map((m, i) => renderMetric(m, i))}
      </div>

      {takeaway && (
        <div
          style={{
            marginTop: 22,
            padding: "16px 26px",
            borderRadius: 12,
            backgroundColor: skin.isDark ? "rgba(105, 201, 130, 0.14)" : "rgba(45, 106, 79, 0.10)",
            borderLeft: `6px solid ${skin.accentPrimary}`,
            display: "flex",
            alignItems: "center",
            gap: 14,
            opacity: takeawaySpring,
            transform: `translateY(${(1 - takeawaySpring) * 10}px)`,
          }}
        >
          <LeafIcon color={skin.accentPrimary} size={24} />
          <div style={{ fontSize: 25, fontWeight: 700, color: skin.ink, lineHeight: 1.3 }}>
            {takeaway}
          </div>
        </div>
      )}
    </CardChrome>
  );
};

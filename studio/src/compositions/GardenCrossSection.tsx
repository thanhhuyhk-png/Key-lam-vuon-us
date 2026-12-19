import React from "react";
import { Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CardChrome } from "../components/CardChrome";
import { FONTS, GardenSkin, getSkin } from "../theme";

export interface CrossSectionPotSpec {
  label: string;              // e.g. "TRAPPED WATER POT" or "TERRACOTTA + PUMICE"
  badge: string;              // e.g. "AVOID" or "IDEAL"
  status: "bad" | "good";
  hasDrainHole: boolean;
  waterPoolPct?: number;      // 0..45 (% of bottom flooded)
  saltCrust?: boolean;        // white mineral crust on surface
  showFlushArrows?: boolean;  // animated clean drainage flow arrows
  oxygenPct?: number;         // e.g. 3 vs 21 (optional)
  metricPill?: string;        // Custom top-right pill e.g. "SALT BUILDUP" (overrides O₂ %)
  rootLabel: string;          // e.g. "Dark, mushy roots" vs "Crisp white roots"
  soilLabel: string;          // e.g. "Dense Peat Mix" vs "50/50 Pumice Mix"
  callouts: {
    yPct: number;             // 0.15..0.85 vertical anchor along pot
    title: string;
    detail: string;
  }[];
}

export interface GardenCrossSectionProps {
  skin?: GardenSkin;
  kicker?: string;
  title: string;
  subtitle?: string;
  badgeRight?: string;
  source?: string;
  leftPot: CrossSectionPotSpec;
  rightPot?: CrossSectionPotSpec;
  bottomSummary?: string;
  durationSec?: number;
}

const PotCutawaySVG: React.FC<{
  pot: CrossSectionPotSpec;
  frame: number;
  fps: number;
  delayFrames: number;
  skin: ReturnType<typeof getSkin>;
}> = ({ pot, frame, fps, delayFrames, skin }) => {
  const isGood = pot.status === "good";
  const accent = isGood ? skin.accentPrimary : skin.accentDanger;
  const f = Math.max(0, frame - delayFrames);

  const rootDraw = interpolate(f, [6, 36], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.cubic),
  });
  const waterRise = interpolate(f, [10, 38], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.cubic),
  });
  const dropPhase = (f % 36) / 36;
  const oxCount = Math.round(
    interpolate(f, [8, 34], [21, pot.oxygenPct ?? (isGood ? 21 : 3)], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.out(Easing.cubic),
    })
  );
  const pillText = pot.metricPill ?? `O₂ ${oxCount}%`;

  const poolHeight = ((pot.waterPoolPct ?? 0) / 100) * 230 * waterRise;
  const potBottomY = 390;
  const soilTopY = 160;

  return (
    <div
      style={{
        flex: 1,
        backgroundColor: skin.surface,
        border: `2px solid ${isGood ? skin.accentPrimary : skin.accentDanger}66`,
        borderTop: `6px solid ${accent}`,
        borderRadius: 18,
        padding: "20px 26px",
        display: "flex",
        flexDirection: "column",
        boxShadow: skin.shadow,
        minHeight: 0,
      }}
    >
      {/* Pot Header */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 8 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <span
            style={{
              padding: "4px 14px",
              borderRadius: 8,
              backgroundColor: accent,
              color: "#FFFFFF",
              fontSize: 17,
              fontWeight: 700,
              letterSpacing: 1.5,
              textTransform: "uppercase",
            }}
          >
            {pot.badge}
          </span>
          <span style={{ fontFamily: FONTS.serif, fontSize: 28, fontWeight: 700, color: skin.ink }}>
            {pot.label}
          </span>
        </div>

        {/* Animated Oxygen Meter Badge */}
        <div
          style={{
            padding: "6px 14px",
            borderRadius: 10,
            backgroundColor: skin.surfaceSoft,
            border: `1.5px solid ${accent}88`,
            fontFamily: FONTS.mono,
            fontSize: 20,
            fontWeight: 700,
            color: accent,
          }}
        >
          {pillText}
        </div>
      </div>

      {/* Main Split: SVG Cross-Section + Leader Callouts */}
      <div style={{ flex: 1, display: "flex", alignItems: "center", gap: 18, minHeight: 0 }}>
        <svg width={340} height={445} viewBox="0 0 340 445" style={{ flexShrink: 0 }}>
          <defs>
            <clipPath id={`soilClip-${pot.status}-${delayFrames}`}>
              <polygon points="62,160 278,160 246,386 94,386" />
            </clipPath>
          </defs>

          {/* Plant Foliage Above Rim */}
          <g>
            <path
              d="M170 162 C152 104, 118 68, 92 48 C126 56, 152 88, 166 130"
              fill={isGood ? "#3C8D5C" : "#9E9B52"}
              stroke={isGood ? "#245A39" : "#6F6C36"}
              strokeWidth={2.5}
            />
            <path
              d="M170 162 C188 100, 224 62, 250 46 C214 58, 190 92, 174 132"
              fill={isGood ? "#4BA56D" : "#B0A85B"}
              stroke={isGood ? "#245A39" : "#6F6C36"}
              strokeWidth={2.5}
            />
            <path
              d="M170 162 C164 96, 165 50, 172 22 C182 54, 180 100, 174 162"
              fill={isGood ? "#57B77B" : "#B8AD62"}
              stroke={isGood ? "#245A39" : "#6F6C36"}
              strokeWidth={2.5}
            />
          </g>

          {/* Soil Body inside Pot Cutaway */}
          <g clipPath={`url(#soilClip-${pot.status}-${delayFrames})`}>
            {/* Base Soil */}
            <rect
              x={55}
              y={soilTopY}
              width={230}
              height={235}
              fill={isGood ? "#6E523A" : "#4A3A2E"}
            />

            {/* Top dry 1-inch band */}
            <rect x={55} y={soilTopY} width={230} height={36} fill={isGood ? "#87694E" : "#8A7158"} opacity={0.85} />

            {/* White Mineral Salt Crust if enabled */}
            {pot.saltCrust && (
              <rect x={55} y={soilTopY} width={230} height={11} fill="#F2ECE1" opacity={0.9 * waterRise} />
            )}

            {/* Pumice / Perlite Air Pockets for Good Soil */}
            {isGood &&
              [
                [98, 205, 6], [135, 226, 5], [212, 212, 6], [244, 240, 5],
                [112, 275, 6], [195, 268, 5], [225, 308, 6], [132, 332, 5],
                [174, 348, 6], [215, 355, 5], [104, 358, 5], [156, 294, 5],
              ].map(([cx, cy, r], k) => (
                <circle key={k} cx={cx} cy={cy} r={r} fill="#EFE6D5" opacity={0.85} />
              ))}

            {/* Trapped Water Pool at Bottom */}
            {poolHeight > 2 && (
              <rect
                x={55}
                y={potBottomY - poolHeight}
                width={230}
                height={poolHeight + 10}
                fill="#2E7FB8"
                opacity={0.62}
              />
            )}

            {/* Animated SVG Root Network */}
            <g
              stroke={isGood ? "#F2E9D4" : "#2D221B"}
              strokeWidth={4.5}
              strokeLinecap="round"
              fill="none"
              strokeDasharray={260}
              strokeDashoffset={260 * rootDraw}
            >
              <path d="M170 162 C168 205, 145 235, 118 282" />
              <path d="M170 162 C172 212, 198 242, 224 294" />
              <path d="M170 162 C170 220, 162 278, 152 338" />
              <path d="M150 236 C132 252, 115 246, 98 258" strokeWidth={3} />
              <path d="M192 246 C210 264, 224 260, 236 272" strokeWidth={3} />
              <path d="M166 266 C182 292, 194 316, 204 348" strokeWidth={3.2} />
            </g>

            {/* Clean Water Flush Flow Arrows Inside Soil */}
            {pot.showFlushArrows &&
              [122, 170, 218].map((xPos, aIdx) => {
                const yOff = ((dropPhase + aIdx * 0.28) % 1) * 190;
                return (
                  <g key={aIdx} transform={`translate(${xPos}, ${176 + yOff})`} opacity={0.9}>
                    <line x1={0} y1={-12} x2={0} y2={8} stroke="#63C5F2" strokeWidth={3.5} strokeLinecap="round" />
                    <polyline points="-6,2 0,10 6,2" fill="none" stroke="#63C5F2" strokeWidth={3.5} strokeLinecap="round" strokeLinejoin="round" />
                  </g>
                );
              })}
          </g>

          {/* Terracotta Pot Shell Cutaway Outline */}
          <path
            d={
              pot.hasDrainHole
                ? "M62 158 L92 390 H146 M194 390 H248 L278 158"
                : "M62 158 L92 390 H248 L278 158"
            }
            fill="none"
            stroke="#C7633B"
            strokeWidth={10}
            strokeLinejoin="round"
            strokeLinecap="round"
          />
          {/* Pot Rim */}
          <rect x={44} y={132} width={252} height={24} rx={6} fill="#D47047" stroke="#A64B28" strokeWidth={3} />

          {/* Draining Droplets Exiting Bottom Hole */}
          {pot.hasDrainHole && pot.showFlushArrows && (
            <g>
              {[0, 0.35, 0.7].map((phaseOff, dIdx) => {
                const p = (dropPhase + phaseOff) % 1;
                return (
                  <circle
                    key={dIdx}
                    cx={160 + dIdx * 10}
                    cy={396 + p * 42}
                    r={5}
                    fill="#47A8E5"
                    opacity={1 - p * 0.8}
                  />
                );
              })}
            </g>
          )}

          {/* Sealed Bottom Warning Pill if No Drainage Hole */}
          {!pot.hasDrainHole && (
            <g>
              <rect x={98} y={398} width={144} height={28} rx={7} fill={skin.accentDanger} />
              <text x={170} y={417} textAnchor="middle" fill="#FFFFFF" fontSize={15} fontWeight={700} fontFamily={FONTS.sans}>
                NO DRAIN HOLE
              </text>
            </g>
          )}
        </svg>

        {/* Right-side Depth Callouts */}
        <div style={{ flex: 1, display: "flex", flexDirection: "column", justifyContent: "space-around", height: "100%", gap: 14 }}>
          {pot.callouts.map((c, cIdx) => {
            const cEnter = spring({
              frame: Math.max(0, f - 10 - cIdx * 9),
              fps,
              config: { damping: 18, stiffness: 110 },
            });
            return (
              <div
                key={cIdx}
                style={{
                  backgroundColor: skin.surfaceSoft,
                  borderLeft: `5px solid ${accent}`,
                  borderRadius: 10,
                  padding: "14px 18px",
                  opacity: cEnter,
                  transform: `translateX(${(1 - cEnter) * 20}px)`,
                }}
              >
                <div style={{ fontSize: 22, fontWeight: 700, color: skin.ink, lineHeight: 1.2 }}>{c.title}</div>
                <div style={{ fontSize: 20, color: skin.inkMuted, marginTop: 4, lineHeight: 1.28 }}>{c.detail}</div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Bottom Spec Strip */}
      <div
        style={{
          marginTop: 10,
          paddingTop: 10,
          borderTop: `1px solid ${skin.border}`,
          display: "flex",
          justifyContent: "space-between",
          fontSize: 20,
          fontWeight: 600,
          color: skin.inkMuted,
        }}
      >
        <span>Soil: <strong style={{ color: skin.ink }}>{pot.soilLabel}</strong></span>
        <span>Roots: <strong style={{ color: accent }}>{pot.rootLabel}</strong></span>
      </div>
    </div>
  );
};

export const GardenCrossSection: React.FC<GardenCrossSectionProps> = ({
  skin: skinName = "parchment",
  kicker = "BELOW THE SOIL LINE",
  title,
  subtitle,
  badgeRight = "X-RAY CUTAWAY",
  source,
  leftPot,
  rightPot,
  bottomSummary,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const skin = getSkin(skinName);

  return (
    <CardChrome
      skin={skinName}
      kicker={kicker}
      title={title}
      subtitle={subtitle}
      badgeRight={badgeRight}
      source={source}
    >
      <div style={{ flex: 1, display: "flex", gap: 28, minHeight: 0 }}>
        <PotCutawaySVG pot={leftPot} frame={frame} fps={fps} delayFrames={0} skin={skin} />
        {rightPot && <PotCutawaySVG pot={rightPot} frame={frame} fps={fps} delayFrames={14} skin={skin} />}
      </div>
      {bottomSummary && (
        <div
          style={{
            marginTop: 14,
            padding: "12px 22px",
            borderRadius: 10,
            backgroundColor: skin.surfaceSoft,
            borderLeft: `5px solid ${skin.accentPrimary}`,
            fontSize: 23,
            fontWeight: 700,
            color: skin.ink,
          }}
        >
          {bottomSummary}
        </div>
      )}
    </CardChrome>
  );
};

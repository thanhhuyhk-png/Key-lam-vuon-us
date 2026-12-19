import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { FONT_FACE_CSS, FONTS, GardenSkin, getSkin, VIDEO_SPEC } from "../theme";

export interface CardChromeProps {
  skin?: GardenSkin;
  kicker?: string;
  title: string;
  subtitle?: string;
  source?: string;
  badgeRight?: string;
  children: React.ReactNode;
}

export const LeafIcon: React.FC<{ color: string; size?: number }> = ({ color, size = 22 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none">
    <path
      d="M5 19C5 11.5 10.5 5 19 5C19 13.5 12.5 19 5 19Z"
      stroke={color}
      strokeWidth={2}
      strokeLinecap="round"
      strokeLinejoin="round"
      fill={color}
      fillOpacity={0.18}
    />
    <path d="M5 19L13.5 10.5" stroke={color} strokeWidth={2} strokeLinecap="round" />
  </svg>
);

export const DropIcon: React.FC<{ color: string; size?: number }> = ({ color, size = 22 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none">
    <path
      d="M12 3.5C12 3.5 6 10.4 6 14.5C6 17.8 8.7 20.5 12 20.5C15.3 20.5 18 17.8 18 14.5C18 10.4 12 3.5 12 3.5Z"
      stroke={color}
      strokeWidth={2}
      fill={color}
      fillOpacity={0.2}
    />
  </svg>
);

export const SunIcon: React.FC<{ color: string; size?: number }> = ({ color, size = 22 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none">
    <circle cx={12} cy={12} r={4.5} stroke={color} strokeWidth={2} fill={color} fillOpacity={0.2} />
    {[0, 45, 90, 135, 180, 225, 270, 315].map((deg) => (
      <line
        key={deg}
        x1={12}
        y1={2.5}
        x2={12}
        y2={5}
        stroke={color}
        strokeWidth={2}
        strokeLinecap="round"
        transform={`rotate(${deg} 12 12)`}
      />
    ))}
  </svg>
);

export const AlertIcon: React.FC<{ color: string; size?: number }> = ({ color, size = 22 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none">
    <path
      d="M12 3.5L21 19.5H3L12 3.5Z"
      stroke={color}
      strokeWidth={2}
      strokeLinejoin="round"
      fill={color}
      fillOpacity={0.18}
    />
    <line x1={12} y1={9.5} x2={12} y2={14} stroke={color} strokeWidth={2.2} strokeLinecap="round" />
    <circle cx={12} cy={16.8} r={1.1} fill={color} />
  </svg>
);

export const BookIcon: React.FC<{ color: string; size?: number }> = ({ color, size = 20 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none">
    <path
      d="M4 5.5C4 4.7 4.7 4 5.5 4H11C12.1 4 13 4.9 13 6V19.5C13 18.7 12.3 18 11.5 18H5.5C4.7 18 4 17.3 4 16.5V5.5Z"
      stroke={color}
      strokeWidth={1.9}
      fill={color}
      fillOpacity={0.14}
    />
    <path
      d="M20 5.5C20 4.7 19.3 4 18.5 4H13C11.9 4 11 4.9 11 6V19.5C11 18.7 11.7 18 12.5 18H18.5C19.3 18 20 17.3 20 16.5V5.5Z"
      stroke={color}
      strokeWidth={1.9}
      fill={color}
      fillOpacity={0.08}
    />
  </svg>
);

export const CardChrome: React.FC<CardChromeProps> = ({
  skin: skinName = "parchment",
  kicker,
  title,
  subtitle,
  source,
  badgeRight,
  children,
}) => {
  const frame = useCurrentFrame();
  const skin = getSkin(skinName);
  const fade = interpolate(frame, [0, 10], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const headerY = interpolate(frame, [0, 12], [14, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const ruleW = interpolate(frame, [4, 22], [0, 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  return (
    <AbsoluteFill
      style={{
        background: skin.bgGradient,
        fontFamily: FONTS.sans,
        color: skin.ink,
        overflow: "hidden",
      }}
    >
      <style>{FONT_FACE_CSS}</style>

      {/* Subtle botanical drafting dot texture */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          backgroundImage: `radial-gradient(${skin.bgPaperDot} 1.5px, transparent 1.5px)`,
          backgroundSize: "28px 28px",
          opacity: 0.9,
        }}
      />

      {/* Fine editorial botanical plate frame (leaves bottom 16% clear for YouTube CC) */}
      <div
        style={{
          position: "absolute",
          left: 42,
          right: 42,
          top: 34,
          bottom: 146,
          border: `1.5px solid ${skin.border}`,
          borderRadius: 16,
          pointerEvents: "none",
          opacity: fade,
        }}
      />

      {/* Corner hairline ticks */}
      {[
        { left: 36, top: 28 },
        { right: 36, top: 28 },
        { left: 36, bottom: 140 },
        { right: 36, bottom: 140 },
      ].map((pos, idx) => (
        <div
          key={idx}
          style={{
            position: "absolute",
            ...pos,
            width: 14,
            height: 14,
            borderTop: idx < 2 ? `3px solid ${skin.accentPrimary}` : undefined,
            borderBottom: idx >= 2 ? `3px solid ${skin.accentPrimary}` : undefined,
            borderLeft: idx % 2 === 0 ? `3px solid ${skin.accentPrimary}` : undefined,
            borderRight: idx % 2 === 1 ? `3px solid ${skin.accentPrimary}` : undefined,
            opacity: fade * 0.8,
          }}
        />
      ))}

      {/* Main Content Container */}
      <div
        style={{
          position: "absolute",
          left: VIDEO_SPEC.marginX,
          right: VIDEO_SPEC.marginX,
          top: VIDEO_SPEC.marginTop,
          bottom: 164,
          display: "flex",
          flexDirection: "column",
          opacity: fade,
        }}
      >
        {/* Header Bar */}
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "flex-start",
            gap: 32,
            transform: `translateY(${headerY}px)`,
            marginBottom: 18,
          }}
        >
          <div style={{ flex: 1 }}>
            {kicker && (
              <div
                style={{
                  display: "inline-flex",
                  alignItems: "center",
                  gap: 10,
                  padding: "6px 16px",
                  borderRadius: 999,
                  backgroundColor: skin.badgeBg,
                  color: skin.badgeText,
                  fontSize: 18,
                  fontWeight: 700,
                  letterSpacing: 1.8,
                  textTransform: "uppercase",
                  marginBottom: 12,
                }}
              >
                <LeafIcon color={skin.isDark ? skin.accentPrimary : "#8BE0A2"} size={17} />
                <span>{kicker}</span>
              </div>
            )}
            <div
              style={{
                fontFamily: FONTS.serif,
                fontSize: 48,
                fontWeight: 700,
                lineHeight: 1.12,
                color: skin.ink,
                letterSpacing: -0.4,
              }}
            >
              {title}
            </div>
            {subtitle && (
              <div
                style={{
                  fontSize: 25,
                  fontWeight: 400,
                  color: skin.inkMuted,
                  marginTop: 7,
                  lineHeight: 1.3,
                }}
              >
                {subtitle}
              </div>
            )}
          </div>

          {badgeRight && (
            <div
              style={{
                flexShrink: 0,
                padding: "10px 20px",
                borderRadius: 10,
                backgroundColor: skin.surfaceSoft,
                border: `1.5px solid ${skin.borderStrong}`,
                color: skin.accentPrimary,
                fontFamily: FONTS.mono,
                fontSize: 20,
                fontWeight: 700,
                letterSpacing: 0.8,
                marginTop: 6,
              }}
            >
              {badgeRight}
            </div>
          )}
        </div>

        {/* Animated Botanical Divider Rule */}
        <div
          style={{
            width: `${ruleW}%`,
            height: 2,
            background: `linear-gradient(90deg, ${skin.accentPrimary} 0%, ${skin.accentWarm} 42%, ${skin.border} 100%)`,
            marginBottom: 24,
            borderRadius: 2,
          }}
        />

        {/* Body Slot */}
        <div style={{ flex: 1, display: "flex", flexDirection: "column", minHeight: 0 }}>
          {children}
        </div>

        {/* Footer Attribution */}
        {source && (
          <div
            style={{
              display: "flex",
              alignItems: "center",
              justifyContent: "space-between",
              marginTop: 14,
              paddingTop: 10,
              borderTop: `1px solid ${skin.border}`,
              fontSize: 19,
              color: skin.inkSubtle,
              letterSpacing: 0.3,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
              <BookIcon color={skin.accentPrimary} size={18} />
              <span>{source}</span>
            </div>
            <span style={{ fontFamily: FONTS.mono, fontSize: 16, opacity: 0.75 }}>
              GARDEN FIELD DATA
            </span>
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};

import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CardChrome } from "../components/CardChrome";
import { FONTS, GardenSkin, getSkin } from "../theme";

export interface DataTableRow {
  label: string;          // e.g. "Soft, Translucent, Yellow Leaves"
  detail: string;         // e.g. "Base feels mushy · Soil stays dark"
  value: string;          // e.g. "OVERWATERED" or "50% Pumice"
  status?: "good" | "warn" | "danger" | "neutral";
  takeaway?: string;      // Optional callout banner when this row is active
}

export interface GardenDataTableProps {
  skin?: GardenSkin;
  kicker?: string;
  title: string;
  subtitle?: string;
  badgeRight?: string;
  source?: string;
  rows: DataTableRow[];
  /** Pin a specific row index (0-based), or set -1 to auto-step through rows smoothly, or -2 to highlight all. */
  activeRow?: number;
  footerCallout?: string;
  durationSec?: number;
}

export const GardenDataTable: React.FC<GardenDataTableProps> = ({
  skin: skinName = "greenhouse",
  kicker = "DIAGNOSTIC MATRIX",
  title,
  subtitle,
  badgeRight,
  source,
  rows,
  activeRow = -1,
  footerCallout,
  durationSec = 6.0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const skin = getSkin(skinName);
  const totalFrames = Math.max(24, Math.round(durationSec * fps));

  // Determine which row is currently illuminated
  let currentIdx = activeRow;
  if (activeRow === -1 && rows.length > 0) {
    const startF = 10;
    const usable = Math.max(12, totalFrames - startF - 8);
    const step = Math.floor(((Math.max(0, frame - startF)) / usable) * rows.length);
    currentIdx = Math.min(rows.length - 1, Math.max(0, step));
  }

  const getStatusColor = (status?: DataTableRow["status"]) => {
    if (status === "good") return skin.accentPrimary;
    if (status === "danger") return skin.accentDanger;
    if (status === "warn") return skin.accentWarm;
    return skin.accentGold;
  };

  const activeTakeaway =
    currentIdx >= 0 && currentIdx < rows.length && rows[currentIdx].takeaway
      ? rows[currentIdx].takeaway
      : footerCallout;

  return (
    <CardChrome
      skin={skinName}
      kicker={kicker}
      title={title}
      subtitle={subtitle}
      badgeRight={badgeRight}
      source={source}
    >
      <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 14, justifyContent: "center" }}>
        {rows.map((row, idx) => {
          const isAll = activeRow === -2;
          const isActive = isAll || idx === currentIdx;
          const statusColor = getStatusColor(row.status);
          const enter = spring({
            frame: Math.max(0, frame - 4 - idx * 5),
            fps,
            config: { damping: 18, stiffness: 115 },
          });

          const dimOpacity = isActive ? 1 : 0.44;
          const scale = isActive && !isAll ? 1.012 : 1.0;

          return (
            <div
              key={idx}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                gap: 24,
                padding: rows.length >= 5 ? "16px 26px" : "20px 28px",
                borderRadius: 14,
                backgroundColor: isActive ? skin.surfaceHighlight : skin.surfaceSoft,
                border: `2px solid ${isActive ? statusColor : skin.border}`,
                borderLeft: `8px solid ${isActive ? statusColor : skin.borderStrong}`,
                boxShadow: isActive ? skin.shadow : "none",
                opacity: enter * dimOpacity,
                transform: `translateY(${(1 - enter) * 12}px) scale(${scale})`,
              }}
            >
              <div style={{ flex: 1, minWidth: 0 }}>
                <div
                  style={{
                    fontFamily: FONTS.serif,
                    fontSize: rows.length >= 5 ? 27 : 31,
                    fontWeight: 700,
                    color: skin.ink,
                    lineHeight: 1.18,
                  }}
                >
                  {row.label}
                </div>
                <div
                  style={{
                    fontSize: rows.length >= 5 ? 20 : 22,
                    color: skin.inkMuted,
                    marginTop: 4,
                    lineHeight: 1.25,
                  }}
                >
                  {row.detail}
                </div>
              </div>

              <div
                style={{
                  flexShrink: 0,
                  padding: "10px 22px",
                  borderRadius: 10,
                  backgroundColor: isActive ? statusColor : skin.surface,
                  border: `1.5px solid ${statusColor}`,
                  color: isActive ? "#FFFFFF" : statusColor,
                  fontFamily: FONTS.display,
                  fontSize: rows.length >= 5 ? 24 : 27,
                  fontWeight: 700,
                  letterSpacing: 0.6,
                  minWidth: 210,
                  textAlign: "center",
                }}
              >
                {row.value}
              </div>
            </div>
          );
        })}
      </div>

      {activeTakeaway && (
        <div
          style={{
            marginTop: 18,
            padding: "15px 24px",
            borderRadius: 12,
            backgroundColor: skin.isDark ? "rgba(232, 153, 84, 0.14)" : "rgba(200, 90, 50, 0.10)",
            borderLeft: `6px solid ${skin.accentWarm}`,
            fontSize: 24,
            fontWeight: 700,
            color: skin.ink,
            opacity: interpolate(frame, [10, 22], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
          }}
        >
          {activeTakeaway}
        </div>
      )}
    </CardChrome>
  );
};

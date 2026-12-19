import React from "react";
import { Composition } from "remotion";
import { VIDEO_SPEC } from "./theme";
import { GardenStatOverlay } from "./compositions/GardenStatOverlay";
import { GardenChapterBadge } from "./compositions/GardenChapterBadge";
import { GardenGaugeCard } from "./compositions/GardenGaugeCard";
import { GardenCrossSection } from "./compositions/GardenCrossSection";
import { GardenSplitWipe } from "./compositions/GardenSplitWipe";
import { GardenDataTable } from "./compositions/GardenDataTable";
import { GardenSourceSpotlight } from "./compositions/GardenSourceSpotlight";
import { GardenTimelineCycle } from "./compositions/GardenTimelineCycle";

const FPS = VIDEO_SPEC.fps;
const asComp = <T,>(c: React.ComponentType<T>) => c as unknown as React.ComponentType<Record<string, unknown>>;
const calcDur = (defaultSec: number) => ({ props }: { props: Record<string, unknown> }) => ({
  durationInFrames: Math.max(24, Math.round((Number(props.durationSec) || defaultSec) * FPS)),
});

export const RemotionRoot: React.FC = () => {
  return (
    <>
      {/* 1. Transparent ProRes 4444 Alpha Stat / Botanical Glossary Callout */}
      <Composition
        id="GardenStatOverlay"
        component={asComp(GardenStatOverlay)}
        width={VIDEO_SPEC.width}
        height={VIDEO_SPEC.height}
        fps={FPS}
        durationInFrames={Math.round(4.2 * FPS)}
        calculateMetadata={calcDur(4.2)}
        defaultProps={{
          mode: "stat",
          kicker: "FIELD DATA",
          heroText: "KEY METRIC",
          subText: "",
          source: "",
          countPrefix: "",
          countSuffix: "",
          countDecimals: 0,
          accent: "green",
          icon: "leaf",
          position: "top-right",
          durationSec: 4.2,
        }}
      />

      {/* 2. Transparent ProRes 4444 Alpha Chapter Opener Pill */}
      <Composition
        id="GardenChapterBadge"
        component={asComp(GardenChapterBadge)}
        width={VIDEO_SPEC.width}
        height={VIDEO_SPEC.height}
        fps={FPS}
        durationInFrames={Math.round(4.0 * FPS)}
        calculateMetadata={calcDur(4.0)}
        defaultProps={{
          badge: "MISTAKE #1",
          title: "Trapped Water & Zero Oxygen",
          subtitle: "Why standard potting mix silently suffocates roots",
          accent: "warm",
          durationSec: 4.0,
        }}
      />

      {/* 3. Multi-Parameter Botanical Instrument Dashboard */}
      <Composition
        id="GardenGaugeCard"
        component={asComp(GardenGaugeCard)}
        width={VIDEO_SPEC.width}
        height={VIDEO_SPEC.height}
        fps={FPS}
        durationInFrames={Math.round(6.0 * FPS)}
        calculateMetadata={calcDur(6.0)}
        defaultProps={{
          skin: "parchment",
          kicker: "ALOE VERA GROWING DIALS",
          title: "The Four Numbers That Keep Aloe Firm & Rot-Free",
          subtitle: "Optimal indoor and patio baseline from university horticulture trials",
          badgeRight: "4-METRIC DASHBOARD",
          source: "University of Florida IFAS · Clemson Cooperative Extension",
          metrics: [
            {
              kind: "scale",
              label: "Soil pH Range",
              min: 4.0,
              max: 9.0,
              optimalMin: 6.0,
              optimalMax: 7.0,
              currentValue: 6.5,
              currentLabel: "6.0–7.0 pH",
              lowLabel: "4.0 Acidic",
              midLabel: "Ideal Sweet Spot",
              highLabel: "9.0 Alkaline",
              note: "Nutrient lockout starts sharply below 5.5 or above 7.8.",
            },
            {
              kind: "dial",
              label: "Daily Bright Light",
              value: 6.5,
              max: 10,
              displayValue: "6–8 hrs",
              statusLabel: "BRIGHT INDIRECT SUN",
              accent: "gold",
              note: "South or west window; acclimate slowly to harsh afternoon rays.",
            },
            {
              kind: "ratio",
              label: "Fast-Draining Mix",
              summaryValue: "Drains in ~8 sec",
              segments: [
                { label: "Potting Mix", percent: 50, color: "soil" },
                { label: "Pumice / Perlite", percent: 30, color: "green" },
                { label: "Coarse Sand", percent: 20, color: "warm" },
              ],
              note: "Avoid fine play sand — it cements wet peat into concrete.",
            },
            {
              kind: "zones",
              label: "Outdoor Hardiness",
              activeZones: [9, 10, 11],
              displayValue: "USDA Zones 9–11",
              indoorNote: "Thrive indoors in Zones 3–8 (keep above 50°F)",
              note: "Cell walls rupture rapidly once frost dips below 40°F.",
            },
          ],
          takeaway: "Quick Check: Push a wooden skewer 2 inches deep — if damp crumbs stick, wait 3 more days.",
          durationSec: 6.0,
        }}
      />

      {/* 4. Animated X-Ray Pot / Soil / Root Cross-Section Cutaway */}
      <Composition
        id="GardenCrossSection"
        component={asComp(GardenCrossSection)}
        width={VIDEO_SPEC.width}
        height={VIDEO_SPEC.height}
        fps={FPS}
        durationInFrames={Math.round(6.5 * FPS)}
        calculateMetadata={calcDur(6.5)}
        defaultProps={{
          skin: "parchment",
          kicker: "UNDER THE SOIL LINE",
          title: "Why Dry Top Soil Still Causes Root Rot",
          subtitle: "What happens inside a sealed pot vs. breathable terracotta + coarse pumice",
          badgeRight: "X-RAY CUTAWAY",
          source: "UC IPM Root Rot Guide · UMD Extension",
          leftPot: {
            label: "Standard Pot + Dense Peat",
            badge: "AVOID",
            status: "bad",
            hasDrainHole: false,
            waterPoolPct: 38,
            saltCrust: true,
            showFlushArrows: false,
            oxygenPct: 3,
            rootLabel: "Dark, mushy rot",
            soilLabel: "100% Bagged Peat",
            callouts: [
              { yPct: 0.2, title: "Top 1\" Looks Dry + Salt Crust", detail: "Tricks you into watering too early." },
              { yPct: 0.55, title: "Zero Air Pockets", detail: "Compacted peat chokes root respiration." },
              { yPct: 0.82, title: "Perched Water Pool", detail: "Standing water breeds Phytophthora in 48h." },
            ],
          },
          rightPot: {
            label: "Terracotta + 50/50 Pumice",
            badge: "IDEAL",
            status: "good",
            hasDrainHole: true,
            waterPoolPct: 0,
            saltCrust: false,
            showFlushArrows: true,
            oxygenPct: 21,
            rootLabel: "Firm white roots",
            soilLabel: "50% Mix · 50% Pumice",
            callouts: [
              { yPct: 0.2, title: "Porous Clay Walls", detail: "Wicks excess moisture out all sides." },
              { yPct: 0.55, title: "Open Mineral Channels", detail: "Keeps root zone rich in fresh oxygen." },
              { yPct: 0.82, title: "Clean 2× Flush Exit", detail: "Excess water & mineral salts drain freely." },
            ],
          },
          bottomSummary: "Rule of Thumb: Roots need air as much as water — if water cannot exit in 10 seconds, swap the mix.",
          durationSec: 6.5,
        }}
      />

      {/* 5. Living Wipe Comparison (Real Photos / Video Stills) */}
      <Composition
        id="GardenSplitWipe"
        component={asComp(GardenSplitWipe)}
        width={VIDEO_SPEC.width}
        height={VIDEO_SPEC.height}
        fps={FPS}
        durationInFrames={Math.round(5.5 * FPS)}
        calculateMetadata={calcDur(5.5)}
        defaultProps={{
          headerKicker: "SIDE-BY-SIDE CHECK",
          headerTitle: "How to Spot Stress Before Roots Collapse",
          left: {
            image: "",
            badge: "AVOID · WATERLOGGED",
            title: "Burnt Tips & Droop",
            tone: "bad",
            bullets: ["Soggy soil + salt crust on rim", "Roots suffocating in stagnant bottom"],
          },
          right: {
            image: "",
            badge: "HEALTHY · BALANCED",
            title: "Vigorous Growth",
            tone: "good",
            bullets: ["Deep waxy green upright leaves", "Clean terracotta drain + airy perlite mix"],
          },
          wipeStartPct: 24,
          wipeEndPct: 50,
          source: "Garden US Field Comparison",
          durationSec: 5.5,
        }}
      />

      {/* 6. Progressive-Highlight Diagnostic / Recipe Table */}
      <Composition
        id="GardenDataTable"
        component={asComp(GardenDataTable)}
        width={VIDEO_SPEC.width}
        height={VIDEO_SPEC.height}
        fps={FPS}
        durationInFrames={Math.round(6.0 * FPS)}
        calculateMetadata={calcDur(6.0)}
        defaultProps={{
          skin: "greenhouse",
          kicker: "LEAF DIAGNOSTIC CHART",
          title: "Read Your Plant's Leaves in 10 Seconds",
          subtitle: "Match the exact symptom to the real root-zone cause",
          badgeRight: "4 SYMPTOM CHECK",
          source: "NC State Extension · Penn State Horticulture",
          activeRow: -1,
          rows: [
            {
              label: "Soft, Yellow, Translucent Base",
              detail: "Leaves bend flat and feel like warm jelly",
              value: "OVERWATERED",
              status: "danger",
              takeaway: "Action: Unpot immediately, trim dark roots, and let dry 48 hours before repotting.",
            },
            {
              label: "Thin, Curled, Inward-Cupped Tips",
              detail: "Soil pulled away from pot wall · bone dry",
              value: "UNDERWATERED",
              status: "warn",
              takeaway: "Action: Soak thoroughly until water exits the drain hole, then discard saucer runoff.",
            },
            {
              label: "Pale, Stretched, Floppy Growth",
              detail: "Wide gaps between leaves leaning toward glass",
              value: "LOW LIGHT",
              status: "neutral",
              takeaway: "Action: Move within 3 feet of a bright south/west window or add a 12-hour LED grow light.",
            },
            {
              label: "Crisp, Upright, Deep-Green Foliage",
              detail: "Firm leaves + fast-draining airy soil",
              value: "THRIVING",
              status: "good",
              takeaway: "Stay consistent: Water deeply only when the top 2 inches are completely dry.",
            },
          ],
          durationSec: 6.0,
        }}
      />

      {/* 7. Broadcast .EDU / USDA Primary Source Spotlight */}
      <Composition
        id="GardenSourceSpotlight"
        component={asComp(GardenSourceSpotlight)}
        width={VIDEO_SPEC.width}
        height={VIDEO_SPEC.height}
        fps={FPS}
        durationInFrames={Math.round(6.0 * FPS)}
        calculateMetadata={calcDur(6.0)}
        defaultProps={{
          skin: "parchment",
          kicker: "UNIVERSITY EXTENSION VERIFIED",
          title: "Why Heavy Flushing Beats Tap-Water Trickles",
          subtitle: "Direct horticultural recommendation on soluble salt buildup in potted trees",
          badgeRight: "UC IPM · .EDU",
          source: "University of California Agriculture & Natural Resources (UC IPM)",
          institution: "University of California · ANR / IPM",
          docCode: "Pub #74156 · Container Salt Management",
          excerptBefore: "Light, frequent watering wets only the upper root zone and leaves dissolved mineral salts behind.",
          highlightedQuote:
            "Leach container media periodically by applying water equal to at least twice the pot volume so soluble salts flush cleanly past the root zone.",
          excerptAfter: "Always allow containers to drain freely; never let pots sit in salty runoff.",
          takeawayLabel: "WHAT THIS MEANS FOR YOUR POT",
          takeawayHeadline: "Flush With 2× Pot Volume Every 2–3 Months",
          takeawayPoints: [
            "Carry the pot to a sink or patio so water drains straight out.",
            "Pour slowly until 2× the pot's volume runs clear from the bottom.",
            "Empty the saucer immediately so salt never wicks back up.",
          ],
          durationSec: 6.0,
        }}
      />

      {/* 8. Animated Step-by-Step Care Cycle / Rescue Protocol */}
      <Composition
        id="GardenTimelineCycle"
        component={asComp(GardenTimelineCycle)}
        width={VIDEO_SPEC.width}
        height={VIDEO_SPEC.height}
        fps={FPS}
        durationInFrames={Math.round(6.0 * FPS)}
        calculateMetadata={calcDur(6.0)}
        defaultProps={{
          skin: "harvest",
          kicker: "4-STEP RESCUE PROTOCOL",
          title: "How to Save a Waterlogged Plant Without Shock",
          subtitle: "Follow this exact timeline so cut roots callus before touching moisture again",
          badgeRight: "7-DAY RECOVERY",
          source: "Clemson Cooperative Extension · UF/IFAS",
          steps: [
            {
              tag: "DAY 1",
              heading: "Unpot & Clean",
              metric: "100% Old Soil Off",
              detail: "Gently shake wet peat free and rinse roots in lukewarm water to inspect rot.",
              accent: "water",
            },
            {
              tag: "DAY 1",
              heading: "Sterile Trim",
              metric: "70% Alcohol Snips",
              detail: "Cut away every mushy dark root back to crisp pale-white healthy tissue.",
              accent: "danger",
            },
            {
              tag: "DAY 2–3",
              heading: "Air-Dry Callus",
              metric: "48 Hours Dry",
              detail: "Rest plant on a dry towel out of direct sun so cut ends seal against fungus.",
              accent: "warm",
            },
            {
              tag: "DAY 4+",
              heading: "Dry Repot",
              metric: "Wait 5 Days to Water",
              detail: "Pot in breathable terracotta + 50/50 pumice mix; hold water until settled.",
              accent: "green",
            },
          ],
          loopBackLabel: "Resumes normal soak-and-dry cycle once new firm center growth appears",
          durationSec: 6.0,
        }}
      />
    </>
  );
};

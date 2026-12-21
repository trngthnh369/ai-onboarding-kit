import { loadFont as loadBeVietnam } from "@remotion/google-fonts/BeVietnamPro";
import { loadFont as loadJetBrains } from "@remotion/google-fonts/JetBrainsMono";

const beVietnam = loadBeVietnam("normal", {
  weights: ["400", "500", "600", "700", "800"],
  subsets: ["vietnamese", "latin"],
});

const jetBrains = loadJetBrains("normal", {
  weights: ["400", "500", "600", "700"],
  subsets: ["vietnamese", "latin"],
});

export const FONTS = {
  sans: `${beVietnam.fontFamily}, "DejaVu Sans", "Liberation Sans", sans-serif`,
  mono: `${jetBrains.fontFamily}, "Liberation Mono", "DejaVu Sans Mono", monospace`,
};

export const COLORS = {
  bg: "#070B14",
  bgElevated: "#0F172A",
  card: "rgba(15, 23, 42, 0.78)",
  cardBorder: "rgba(148, 163, 184, 0.18)",
  cardBorderGlow: "rgba(56, 189, 248, 0.45)",
  textPrimary: "#F8FAFC",
  textSecondary: "#94A3B8",
  textMuted: "#64748B",
  cyan: "#38BDF8",
  indigo: "#818CF8",
  emerald: "#10B981",
  amber: "#F59E0B",
  rose: "#F43F5E",
};

export type PromoVideoProps = {
  companyName: string;
  teamName: string;
  repoUrl: string;
};

export const DEFAULT_PROPS: PromoVideoProps = {
  companyName: "AI Onboarding Kit",
  teamName: "AI Automation Team",
  repoUrl: "git clone <url-repo-cong-ty>/ai-onboarding-kit",
};

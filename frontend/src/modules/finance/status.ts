import statuses from "./generated/statuses.json";

type Tone = "good" | "warn" | "bad" | "neutral";
const MACHINES = statuses as Record<string, { states: Record<string, { label: string; tone: Tone }> }>;

export const stateOf = (machine: string, code: string) =>
  MACHINES[machine]?.states[code] ?? { label: code.replace(/_/g, " ").toLowerCase(), tone: "neutral" as Tone };

const TONES: Record<Tone, string> = {
  good: "bg-emerald-50 text-emerald-700", warn: "bg-amber-50 text-amber-700",
  bad: "bg-red-50 text-red-700", neutral: "bg-slate-100 text-slate-600",
};
export const toneClass = (t: Tone) => TONES[t];

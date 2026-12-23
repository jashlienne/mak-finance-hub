import { Card } from "@/components/ui/primitives";
import type { TimelineItem } from "@/modules/finance/types";

/** Same history panel on every document (ERPNext-style sidebar): audit rows + approval decisions, newest first. */
export function Timeline({ items }: { items: TimelineItem[] }) {
  return (
    <Card className="p-4">
      <p className="mb-3 text-[11px] font-bold uppercase tracking-wide text-slate-400">History</p>
      <ol className="space-y-3 text-sm">
        {items.map((i) => (
          <li key={i.id}><p className="font-semibold text-slate-700">{i.action}</p><p className="text-xs text-slate-400">{i.actor} · {i.at}</p></li>
        ))}
      </ol>
    </Card>
  );
}

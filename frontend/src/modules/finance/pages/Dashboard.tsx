"use client";
import { AsyncView } from "@/components/ui/AsyncView";
import { Card, Money, PageHeader, StatTile } from "@/components/ui/primitives";
import { useSession } from "@/context/SessionProvider";
import { useAsync } from "@/hooks/useAsync";
import { financeApi } from "../api";

/** Renders what the server sends. Labels, grouping and which groups a viewer may see are decided in backend reports/domain.py. */
export function Dashboard() {
  const s = useSession();
  const can = s.can("view_profit_and_cash");
  const state = useAsync(() => financeApi.summary(can), [can]);
  return (
    <>
      <PageHeader title="Dashboard" subtitle="Where each ringgit goes: from the customer, through us, to partners, delivery and the gateway." />
      <AsyncView state={state}>{(d) => (
        <>
          <div className="mb-6 grid grid-cols-2 gap-3 lg:grid-cols-4">
            <StatTile label="Gross sales" value={String(d.totals.gross_merchandise_value)} />
            <StatTile label="Lalamove wallet" value={String(d.totals.wallet_balance)} hint="Prepaid balance" />
          </div>
          <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
            {d.waterfall.map((g) => (
              <Card key={g.id} className="p-4">
                <h2 className="mb-3 text-sm font-extrabold">{g.title}</h2>
                <ul className="space-y-1.5 text-sm">{g.rows.map((r) => <li key={r.label} className="flex justify-between"><span className="text-slate-500">{r.label}</span><Money value={r.value} /></li>)}</ul>
                <div className="mt-3 flex justify-between border-t border-slate-100 pt-2 text-sm font-bold"><span>{g.total.label}</span><Money value={g.total.value} /></div>
              </Card>
            ))}
          </div>
        </>
      )}</AsyncView>
    </>
  );
}

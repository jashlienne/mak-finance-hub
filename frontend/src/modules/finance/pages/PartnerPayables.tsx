"use client";
import { AsyncView } from "@/components/ui/AsyncView";
import { Button, Card, DataTable, Money, PageHeader, type Column } from "@/components/ui/primitives";
import { useSession } from "@/context/SessionProvider";
import { useAsync } from "@/hooks/useAsync";
import { financeApi } from "../api";
import type { Payable } from "../types";

const columns: Column<Payable>[] = [
  { key: "p", header: "Partner", render: (r) => <span className="font-semibold">{r.partner_name}</span> },
  { key: "n", header: "Unpaid orders", align: "right", render: (r) => r.order_count },
  { key: "a", header: "We owe", align: "right", render: (r) => <Money value={r.amount} /> },
  { key: "s", header: "Can we pay?", render: (r) => r.can_pay ? "Ready" : <span className="text-amber-700">{r.hold_reason}</span> },
];

export function PartnerPayables() {
  const s = useSession();
  const state = useAsync(() => financeApi.payables(), []);
  return (
    <>
      <PageHeader title="Partner payouts" subtitle="What we owe each partner for unpaid orders. Staff prepare, the boss approves, the bank statement confirms."
        actions={s.can("prepare_payout") && <Button variant="primary" onClick={() => financeApi.createPayoutBatch().then(state.reload)}>Prepare payout batch</Button>} />
      <Card><AsyncView state={state}>{(rows) => <DataTable columns={columns} rows={rows} rowKey={(r) => r.partner_id} empty="Nothing owed right now." />}</AsyncView></Card>
    </>
  );
}

"use client";
import { AsyncView } from "@/components/ui/AsyncView";
import { Button, Card, DataTable, Money, PageHeader, StatTile, type Column } from "@/components/ui/primitives";
import { useSession } from "@/context/SessionProvider";
import { useAsync } from "@/hooks/useAsync";
import { humanize } from "@/lib/money";
import { financeApi } from "../api";
import type { WalletTx } from "../types";

const columns: Column<WalletTx>[] = [
  { key: "d", header: "Date", render: (r) => r.occurred_on },
  { key: "k", header: "Type", render: (r) => humanize(r.kind) },
  { key: "o", header: "Order", render: (r) => r.order_ref ?? "—" },
  { key: "a", header: "Amount", align: "right", render: (r) => <Money value={r.amount} /> },
];

/** The prepaid Lalamove balance. Top-ups are assets; each delivery uses balance and becomes delivery cost. */
export function Wallet() {
  const s = useSession();
  const state = useAsync(() => financeApi.wallet(), []);
  const topUp = () => financeApi.topUpWallet({ amount: "200.00", occurred_on: new Date().toISOString().slice(0, 10) }).then(state.reload);   // TODO: real form
  return (
    <>
      <PageHeader title="Lalamove wallet" subtitle="Prepaid balance. Each delivery uses some of it; top up before it runs out."
        actions={s.can("record_wallet_topup") && <Button variant="primary" onClick={topUp}>Record top-up</Button>} />
      <AsyncView state={state}>{(d) => (
        <>
          <div className="mb-6 max-w-xs"><StatTile label="Balance" value={d.balance} tone={d.is_low ? "bad" : "good"} hint={d.is_low ? `Below RM ${d.low_balance_threshold}. Top up soon.` : "Healthy"} /></div>
          <Card><DataTable columns={columns} rows={d.transactions} rowKey={(r) => r.id} empty="No wallet activity yet." /></Card>
        </>
      )}</AsyncView>
    </>
  );
}

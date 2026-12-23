"use client";
import { AsyncView } from "@/components/ui/AsyncView";
import { Button, Card, DataTable, Money, PageHeader, StatusBadge, type Column } from "@/components/ui/primitives";
import { useSession } from "@/context/SessionProvider";
import { useAsync } from "@/hooks/useAsync";
import { humanize } from "@/lib/money";
import { financeApi } from "../api";
import type { ApprovalItem } from "../types";

/** Everything waiting for a decision, from every module, through the one approval engine. */
export function Approvals() {
  const s = useSession();
  const state = useAsync(() => financeApi.approvals(), []);
  const decide = (id: string, d: "APPROVED" | "REJECTED" | "RETURNED") => financeApi.decide(id, d).then(state.reload);

  const columns: Column<ApprovalItem>[] = [
    { key: "k", header: "What", render: (r) => <span className="font-semibold">{humanize(r.kind)}</span> },
    { key: "n", header: "Details", render: (r) => r.note },
    { key: "a", header: "Amount", align: "right", render: (r) => <Money value={r.amount} /> },
    { key: "by", header: "Prepared by", render: (r) => r.requested_by },
    { key: "st", header: "Status", render: (r) => <StatusBadge machine="approval" status={r.status} /> },
    { key: "do", header: "", render: (r) => s.email !== r.requested_by && (
      <div className="flex gap-1.5"><Button variant="primary" onClick={() => decide(r.id, "APPROVED")}>Approve</Button><Button onClick={() => decide(r.id, "RETURNED")}>Return</Button><Button variant="danger" onClick={() => decide(r.id, "REJECTED")}>Reject</Button></div>) },
  ];

  return (
    <>
      <PageHeader title="Approvals" subtitle="Payouts, refunds and expenses waiting for a decision. You cannot approve what you prepared." />
      <Card><AsyncView state={state}>{(rows) => <DataTable columns={columns} rows={rows} rowKey={(r) => r.id} empty="Nothing is waiting for approval." />}</AsyncView></Card>
    </>
  );
}

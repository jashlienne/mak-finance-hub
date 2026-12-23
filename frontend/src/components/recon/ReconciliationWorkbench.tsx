"use client";
import { useState } from "react";
import { AsyncView } from "@/components/ui/AsyncView";
import { Button, Card, DataTable, Money, PageHeader, StatusBadge, Toast, type Column } from "@/components/ui/primitives";
import { useSession } from "@/context/SessionProvider";
import { useAsync } from "@/hooks/useAsync";
import { financeApi } from "@/modules/finance/api";
import { reconProviders } from "@/modules/finance/providers";
import type { ReconRow } from "@/modules/finance/types";

/** One component for every provider. A new provider = one entry in providers.ts. */
export function ReconciliationWorkbench({ provider }: { provider: string }) {
  const ui = reconProviders[provider];
  const s = useSession();
  const state = useAsync(() => financeApi.recon(provider), [provider]);
  const [toast, setToast] = useState("");

  const columns: Column<ReconRow>[] = [
    { key: "id", header: "Statement ID", render: (r) => <span className="font-mono text-xs">{r.external_id}</span> },
    { key: "ref", header: "Order", render: (r) => r.order_ref },
    { key: "date", header: "Date", render: (r) => r.occurred_on },
    { key: "amt", header: ui.amountLabel, align: "right", render: (r) => <Money value={r.amount} /> },
    { key: "exp", header: ui.expectedLabel, align: "right", render: (r) => <Money value={r.expected_amount} /> },
    { key: "var", header: "Variance", align: "right", render: (r) => <Money value={r.variance} /> },
    { key: "st", header: "Status", render: (r) => <StatusBadge machine={ui.machine} status={r.status} /> },
  ];

  const archive = async () => { const r = await financeApi.archiveReconciled(provider); setToast(`Archived ${r.archived} rows`); state.reload(); setTimeout(() => setToast(""), 2500); };

  return (
    <>
      <PageHeader title={ui.title} subtitle={ui.subtitle} actions={<>
        {s.can("import_statement") && <Button variant="primary" onClick={() => setToast("TODO: file picker → financeApi.importStatement")}>Import statement</Button>}
        {s.can("archive_reconciled") && <Button onClick={archive}>Archive reconciled</Button>}
      </>} />
      <Card><AsyncView state={state}>{(d) => <DataTable columns={columns} rows={d.rows} rowKey={(r) => r.external_id} empty="No statement rows yet. Import a statement to start." />}</AsyncView></Card>
      {toast && <Toast message={toast} />}
    </>
  );
}

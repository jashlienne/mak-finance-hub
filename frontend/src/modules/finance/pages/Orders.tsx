"use client";
import { useState } from "react";
import { AsyncView } from "@/components/ui/AsyncView";
import { Button, Card, DataTable, Modal, Money, PageHeader, StatusBadge, type Column } from "@/components/ui/primitives";
import { useSession } from "@/context/SessionProvider";
import { useAsync } from "@/hooks/useAsync";
import { financeApi } from "../api";
import type { OrderRow, Preview } from "../types";

export function Orders() {
  const s = useSession();
  const can = s.can("view_profit_and_cash");
  const [q, setQ] = useState("");
  const [open, setOpen] = useState(false);
  const state = useAsync(() => financeApi.orders(can, q), [can, q]);

  const columns: Column<OrderRow>[] = [
    { key: "ref", header: "Order", render: (r) => <span className="font-semibold">{r.order_ref}</span> },
    { key: "partner", header: "Partner", render: (r) => r.partner_name },
    { key: "total", header: "Customer paid", align: "right", render: (r) => <Money value={r.total_amount} /> },
    { key: "share", header: "Partner share", align: "right", render: (r) => <Money value={r.partner_share} /> },
    ...(can ? [{ key: "net", header: "Platform net", align: "right" as const, render: (r: OrderRow) => <Money value={r.platform_net} /> }] : []),
    { key: "tng", header: "TNG", render: (r) => <StatusBadge machine="order.tng" status={r.tng_status} /> },
    { key: "del", header: "Delivery", render: (r) => <StatusBadge machine="order.delivery_recon" status={r.delivery_recon_status} /> },
    { key: "pay", header: "Payout", render: (r) => <StatusBadge machine="order.payout" status={r.payout_status} /> },
  ];

  return (
    <>
      <PageHeader title="Orders" subtitle="Every order as recorded, with its money split frozen at that moment."
        actions={<>{s.can("export_data") && <a href={financeApi.exportOrdersUrl}><Button>Export CSV</Button></a>}{s.can("record_order") && <Button variant="primary" onClick={() => setOpen(true)}>Record order</Button>}</>} />
      <input className="mb-4 w-full max-w-sm rounded-xl border border-slate-200 px-3 py-2 text-sm" placeholder="Search order or partner" value={q} onChange={(e) => setQ(e.target.value)} />
      <Card><AsyncView state={state}>{(rows) => <DataTable columns={columns} rows={rows} rowKey={(r) => r.order_ref} empty="No orders match." />}</AsyncView></Card>
      {open && <RecordOrderModal onClose={() => { setOpen(false); state.reload(); }} />}
    </>
  );
}

function RecordOrderModal({ onClose }: { onClose: () => void }) {
  const [v, setV] = useState({ food_subtotal: "", platform_fee: "", customer_delivery_fee: "" });
  const [preview, setPreview] = useState<Preview | null>(null);
  const set = (k: keyof typeof v) => (e: React.ChangeEvent<HTMLInputElement>) => setV({ ...v, [k]: e.target.value });
  const field = (k: keyof typeof v, label: string) => (
    <label className="block text-xs font-bold text-slate-500">{label}
      <input inputMode="decimal" className="mt-1 w-full rounded-xl border border-slate-200 px-3 py-2 text-sm font-normal" value={v[k]} onChange={set(k)} onBlur={() => financeApi.previewOrder(v).then(setPreview)} />
    </label>
  );
  return (
    <Modal title="Record order" onClose={onClose}>
      <div className="space-y-3">
        {field("food_subtotal", "Food subtotal")}{field("platform_fee", "Platform fee")}{field("customer_delivery_fee", "Delivery fee")}
        {preview && <div className="rounded-xl bg-slate-50 p-3 text-sm"><p>Customer pays <Money value={preview.total_amount} /></p><p>Partner gets <Money value={preview.partner_share} /></p></div>}
        <div className="flex justify-end gap-2"><Button onClick={onClose}>Cancel</Button><Button variant="primary" onClick={() => financeApi.recordOrder(v).then(onClose)}>Save order</Button></div>
      </div>
    </Modal>
  );
}

"use client";
import { AsyncView } from "@/components/ui/AsyncView";
import { Card, DataTable, Money, PageHeader, StatusBadge, type Column } from "@/components/ui/primitives";
import { useAsync } from "@/hooks/useAsync";
import { financeApi } from "../api";
import type { Expense } from "../types";

const columns: Column<Expense>[] = [
  { key: "date", header: "Date", render: (r) => r.expense_date },
  { key: "title", header: "Expense", render: (r) => <span className="font-semibold">{r.title}</span> },
  { key: "cat", header: "Category", render: (r) => r.category },
  { key: "amt", header: "Amount", align: "right", render: (r) => <Money value={r.amount} /> },
  { key: "st", header: "Status", render: (r) => <StatusBadge machine="expense" status={r.status} /> },
];

export function Expenses() {
  const state = useAsync(() => financeApi.expenses(), []);
  return (
    <>
      <PageHeader title="Expenses (OPEX)" subtitle="Staff prepare, the boss approves. Voiding keeps the record; nothing is deleted." />
      <Card><AsyncView state={state}>{(d) => <DataTable columns={columns} rows={d.results} rowKey={(r) => r.id} empty="No expenses recorded." />}</AsyncView></Card>
    </>
  );
}

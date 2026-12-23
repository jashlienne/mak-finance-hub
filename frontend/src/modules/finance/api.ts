/**
 * The ONLY place the finance UI fetches. Mock mode swaps in demo data; real mode goes through the
 * Next.js connection (/api/* -> Django). Pages never call fetch themselves.
 */
import { USE_MOCK } from "@/context/SessionProvider";
import { api } from "@/lib/http";
import * as M from "./mock/data";
import { previewEconomics } from "./mock/economics";
import type { ApprovalItem, ExpensesResponse, OrderRow, Partner, Payable, Preview, ReconResponse, SummaryResponse, WalletResponse } from "./types";

const later = <T,>(v: T) => new Promise<T>((r) => setTimeout(() => r(v), 150));
const view = (canProfit: boolean) => (canProfit ? "boss" : "finance_staff");
const list = async <T,>(path: string) => (await api<{ results: T[] }>(path)).results;

export const financeApi = {
  summary: (canProfit: boolean): Promise<SummaryResponse> => USE_MOCK ? later(M.summary[view(canProfit)]) : api("/finance/reports/summary/"),

  orders: async (canProfit: boolean, q = ""): Promise<OrderRow[]> => {
    if (!USE_MOCK) return list(`/finance/orders/?q=${encodeURIComponent(q)}`);
    return later(M.orders[view(canProfit)].filter((r) => (r.order_ref + r.partner_name).toLowerCase().includes(q.toLowerCase())));
  },
  partners: (): Promise<Partner[]> => USE_MOCK ? later(M.partners) : list("/finance/partners/"),
  previewOrder: async (v: { food_subtotal: string; platform_fee: string; customer_delivery_fee: string }): Promise<Preview> => {
    if (!USE_MOCK) return api("/finance/orders/preview/", { method: "POST", json: v });
    const r = previewEconomics({ food: v.food_subtotal, platform_fee: v.platform_fee, delivery_fee: v.customer_delivery_fee, commission_rate: "0.10", mdr_rate: "0.012" });
    return { total_amount: r.total, commission_amount: r.commission, partner_share: r.partner_share, mdr_amount: r.mdr };
  },
  recordOrder: (v: Record<string, unknown>) => USE_MOCK ? later({ order_ref: "MAK-DEMO" }) : api("/finance/orders/record/", { method: "POST", json: v }),

  recon: (provider: string): Promise<ReconResponse> => USE_MOCK ? later(M.recon[provider]) : api(`/finance/reconciliation/${provider}/`),
  importStatement: (provider: string, content: string) => USE_MOCK ? later({ ok: true }) : api(`/finance/reconciliation/${provider}/import/`, { method: "POST", json: { content } }),
  archiveReconciled: (provider: string) => USE_MOCK ? later({ archived: 0 }) : api<{ archived: number }>(`/finance/reconciliation/${provider}/archive/`, { method: "POST" }),

  payables: (): Promise<Payable[]> => USE_MOCK ? later(M.payables) : list("/finance/payouts/payables/"),
  createPayoutBatch: () => USE_MOCK ? later({ reference: "PAY-DEMO" }) : api("/finance/payouts/batches/", { method: "POST" }),

  expenses: (): Promise<ExpensesResponse> => USE_MOCK ? later(M.expenses) : api("/finance/expenses/"),
  addExpense: (v: Record<string, unknown>) => USE_MOCK ? later({ ok: true }) : api("/finance/expenses/", { method: "POST", json: v }),

  wallet: (): Promise<WalletResponse> => USE_MOCK ? later(M.wallet) : api("/finance/wallet/"),
  topUpWallet: (v: { amount: string; occurred_on: string }) => USE_MOCK ? later({ ok: true }) : api("/finance/wallet/top-ups/", { method: "POST", json: v }),

  approvals: (): Promise<ApprovalItem[]> => USE_MOCK ? later(M.approvals) : list("/finance/approvals/?status=PENDING"),
  decide: (id: string, decision: "APPROVED" | "REJECTED" | "RETURNED", note = "") =>
    USE_MOCK ? later({ ok: true }) : api(`/finance/approvals/${id}/decide/`, { method: "POST", json: { decision, note } }),

  exportOrdersUrl: "/api/finance/reports/orders.csv",
};

/** Small demo dataset for design review (NEXT_PUBLIC_USE_MOCK=1). Shapes match types.ts exactly. */
import type { ApprovalItem, ExpensesResponse, OrderRow, Partner, Payable, ReconResponse, SummaryResponse, WalletResponse } from "../types";

export const partners: Partner[] = [
  { id: "p1", display_name: "Dapur Aisyah", kind: "chef" },
  { id: "p2", display_name: "Kopitiam Ah Seng", kind: "merchant" },
];

const base = { ordered_at: "2026-12-20", mdr_amount: "0.48" };
export const orders: { boss: OrderRow[]; finance_staff: OrderRow[] } = {
  boss: [
    { ...base, order_ref: "MAK-2026-1001", partner_name: "Dapur Aisyah", food_subtotal: "30.00", platform_fee: "2.00", customer_delivery_fee: "8.00", total_amount: "40.00", partner_share: "27.00", lalamove_cost: "8.00", tng_status: "MATCHED", delivery_recon_status: "MATCHED_PROFITABLE", payout_status: "UNPAID", commission_amount: "3.00", delivery_margin: "0.00", platform_net: "4.52" },
    { ...base, order_ref: "MAK-2026-1002", partner_name: "Kopitiam Ah Seng", food_subtotal: "50.00", platform_fee: "1.50", customer_delivery_fee: "6.00", total_amount: "57.50", partner_share: "45.00", lalamove_cost: null, tng_status: "PENDING_SETTLEMENT", delivery_recon_status: "UNRECONCILED", payout_status: "UNPAID", commission_amount: "5.00", delivery_margin: "0.00", platform_net: "5.81" },
  ],
  finance_staff: [],
};
orders.finance_staff = orders.boss.map(({ commission_amount, delivery_margin, platform_net, ...rest }) => rest);

export const summary: { boss: SummaryResponse; finance_staff: SummaryResponse } = {
  boss: {
    totals: { gross_merchandise_value: "97.50", wallet_balance: "192.00" },
    waterfall: [
      { id: "inflow", title: "1. Inflow from TNG", profit_only: false, rows: [{ label: "Platform fee", value: "3.50" }, { label: "Delivery paid", value: "14.00" }], total: { label: "Gross total", value: "97.50" } },
      { id: "take", title: "2. Mak-Online take", profit_only: true, rows: [{ label: "Food commission", value: "8.00" }, { label: "Platform fee", value: "3.50" }, { label: "Delivery margin", value: "6.00" }], total: { label: "Net platform revenue", value: "17.50" } },
      { id: "outflows", title: "3. Partner outflows", profit_only: false, rows: [{ label: "Partner share", value: "72.00" }, { label: "Delivery (Lalamove)", value: "8.00" }, { label: "TNG MDR", value: "1.17" }], total: { label: "External outflows", value: "81.17" } },
      { id: "profit", title: "4. Operating profit", profit_only: true, rows: [{ label: "Gross retained", value: "17.50" }, { label: "Operating expenses", value: "-12.00" }, { label: "TNG MDR", value: "-1.17" }], total: { label: "Net profit", value: "4.33" } },
    ],
  },
  finance_staff: { totals: { gross_merchandise_value: "97.50", wallet_balance: "192.00" }, waterfall: [] },
};
summary.finance_staff.waterfall = summary.boss.waterfall.filter((g) => !g.profit_only);

export const payables: Payable[] = [
  { partner_id: "p1", partner_name: "Dapur Aisyah", order_count: 1, amount: "27.00", can_pay: true, hold_reason: "" },
  { partner_id: "p2", partner_name: "Kopitiam Ah Seng", order_count: 1, amount: "45.00", can_pay: false, hold_reason: "No verified bank details" },
];

export const expenses: ExpensesResponse = {
  total: "12.00",
  results: [{ id: "e1", expense_date: "2026-12-18", category: "Software", title: "Domain renewal", amount: "12.00", status: "APPROVED", payment_method: "Corporate Bank" }],
};

export const recon: Record<string, ReconResponse> = {
  tng: { provider: "tng", rows: [{ external_id: "T-88", order_ref: "MAK-2026-1001", occurred_on: "2026-12-21", amount: "39.52", expected_amount: "40.00", variance: "-0.48", status: "MATCHED" }] },
  lalamove: { provider: "lalamove", rows: [{ external_id: "L-12", order_ref: "MAK-2026-1001", occurred_on: "2026-12-20", amount: "8.00", expected_amount: "8.00", variance: "0.00", status: "MATCHED_PROFITABLE" }] },
};

export const wallet: WalletResponse = {
  balance: "192.00", low_balance_threshold: "200.00", is_low: true,
  transactions: [
    { id: "w1", kind: "TOP_UP", amount: "200.00", occurred_on: "2026-12-15", order_ref: null },
    { id: "w2", kind: "USAGE", amount: "-8.00", occurred_on: "2026-12-20", order_ref: "MAK-2026-1001" },
  ],
};

export const approvals: ApprovalItem[] = [
  { id: "a1", kind: "payout_batch", amount: "27.00", note: "PAY-20261223-1", status: "PENDING", requested_by: "staff@mak-online.com", requested_at: "2026-12-23" },
  { id: "a2", kind: "expense", amount: "450.00", note: "Server hosting (annual)", status: "PENDING", requested_by: "staff@mak-online.com", requested_at: "2026-12-22" },
];

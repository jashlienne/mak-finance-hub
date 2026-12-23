/** Money is ALWAYS a string. Status codes are the backend state-machine codes. */
export type Money = string;

export type Partner = { id: string; display_name: string; kind: "chef" | "merchant" };
export type OrderRow = {
  order_ref: string; ordered_at: string; partner_name: string;
  food_subtotal: Money; platform_fee: Money; customer_delivery_fee: Money; total_amount: Money; partner_share: Money;
  mdr_amount: Money; lalamove_cost: Money | null;
  tng_status: string; delivery_recon_status: string; payout_status: string;
  commission_amount?: Money; delivery_margin?: Money; platform_net?: Money;   // profit fields: absent for finance staff
};
export type Preview = { total_amount: Money; commission_amount: Money; partner_share: Money; mdr_amount: Money };

export type WaterfallGroup = { id: string; title: string; profit_only: boolean; rows: { label: string; value: Money }[]; total: { label: string; value: Money } };
export type SummaryResponse = { totals: Record<string, Money | string>; waterfall: WaterfallGroup[] };

export type Payable = { partner_id: string; partner_name: string; order_count: number; amount: Money; can_pay: boolean; hold_reason: string };
export type Expense = { id: string; expense_date: string; category: string; title: string; amount: Money; status: string; payment_method: string };
export type ExpensesResponse = { results: Expense[]; total: Money };

export type ReconRow = { external_id: string; order_ref: string; occurred_on: string; amount: Money; expected_amount: Money | null; variance: Money | null; status: string };
export type ReconResponse = { provider: string; rows: ReconRow[] };

export type WalletTx = { id: string; kind: "TOP_UP" | "USAGE" | "ADJUSTMENT"; amount: Money; occurred_on: string; order_ref: string | null };
export type WalletResponse = { balance: Money; low_balance_threshold: Money; is_low: boolean; transactions: WalletTx[] };

export type ApprovalItem = { id: string; kind: string; amount: Money; note: string; status: string; requested_by: string; requested_at: string };
export type TimelineItem = { id: string; action: string; actor: string; at: string };

/**
 * MOCK ONLY. Mirrors backend/apps/finance/orders/domain.py so the demo form can preview without a server.
 * Integer cents, half-up rounding. Guarded by __tests__/economics.test.ts against /contract/order_economics_cases.json,
 * so it cannot silently drift from the backend.
 */
const toCents = (v: string) => Math.round(Number(v || "0") * 100);
const fromCents = (c: number) => (c / 100).toFixed(2);
const mulRate = (cents: number, rate: string) => { const ppm = Math.round(Number(rate) * 1_000_000); return Math.floor((cents * ppm * 2 + 1_000_000) / 2_000_000); };

export function previewEconomics(i: { food: string; platform_fee: string; delivery_fee: string; commission_rate: string; mdr_rate: string }) {
  const food = toCents(i.food);
  const total = food + toCents(i.platform_fee) + toCents(i.delivery_fee);
  const commission = mulRate(food, i.commission_rate);
  return { total: fromCents(total), commission: fromCents(commission), partner_share: fromCents(food - commission), mdr: fromCents(mulRate(total, i.mdr_rate)) };
}

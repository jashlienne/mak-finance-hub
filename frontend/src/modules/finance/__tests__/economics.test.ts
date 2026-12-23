import { describe, expect, it } from "vitest";
import cases from "../../../../../contract/order_economics_cases.json";
import { previewEconomics } from "../mock/economics";

describe("mock preview matches the backend contract", () => {
  for (const c of cases) {
    it(c.name, () => {
      const r = previewEconomics({ food: c.food, platform_fee: c.platform_fee, delivery_fee: c.delivery_fee, commission_rate: c.commission_rate, mdr_rate: c.mdr_rate });
      expect(r).toEqual({ total: c.expect.total, commission: c.expect.commission, partner_share: c.expect.partner_share, mdr: c.expect.mdr });
    });
  }
});

/** One entry per statement provider. The backend registers the parser + rule; the UI only needs a title and column labels. */
export type ProviderUI = { title: string; subtitle: string; amountLabel: string; expectedLabel: string; machine: string };

export const reconProviders: Record<string, ProviderUI> = {
  tng: { title: "TNG settlements", subtitle: "Match TNG payouts to recorded orders. Mismatches need a look before month-end.", amountLabel: "Settled", expectedLabel: "Order total", machine: "recon.entry" },
  lalamove: { title: "Delivery (Lalamove)", subtitle: "Match Lalamove charges to orders. Each match uses up wallet balance and shows delivery margin.", amountLabel: "Charged", expectedLabel: "Delivery fee", machine: "recon.entry" },
};

"use client";
import { createContext, useContext, useMemo, useState } from "react";
import roles from "@/modules/finance/generated/roles.json";

export const USE_MOCK = process.env.NEXT_PUBLIC_USE_MOCK === "1";
export type FinanceRole = keyof typeof roles;

type Session = { email: string; role: FinanceRole | null; mockRole: FinanceRole; setMockRole: (r: FinanceRole) => void; can: (capability?: string) => boolean };
const Ctx = createContext<Session | null>(null);

/** TODO(server): in real mode, load { email, role } from GET /api/auth/me/ instead of the mock selector. */
export function SessionProvider({ children }: { children: React.ReactNode }) {
  const [mockRole, setMockRole] = useState<FinanceRole>("superadmin");
  const value = useMemo<Session>(() => ({
    email: USE_MOCK ? "demo@mak-online.com" : "",
    role: mockRole, mockRole, setMockRole,
    can: (capability) => !capability || (roles[mockRole] as string[]).includes(capability),
  }), [mockRole]);
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export const useSession = () => {
  const s = useContext(Ctx);
  if (!s) throw new Error("useSession must be used inside SessionProvider");
  return s;
};

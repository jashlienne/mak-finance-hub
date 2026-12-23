"use client";
import { ModuleShell } from "@/components/layout/ModuleShell";
import { SessionProvider } from "@/context/SessionProvider";
import { financeNav } from "@/modules/finance/definition";

export default function FinanceLayout({ children }: { children: React.ReactNode }) {
  return <SessionProvider><ModuleShell title="Mak Finance Hub" nav={financeNav}>{children}</ModuleShell></SessionProvider>;
}

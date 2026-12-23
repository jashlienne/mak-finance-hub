"use client";
import { usePathname } from "next/navigation";
import { Card, EmptyState, PageHeader } from "@/components/ui/primitives";
import { findNavItem } from "../definition";

export function ComingSoon() {
  const item = findNavItem(usePathname());
  return (
    <>
      <PageHeader title={item?.label ?? "Not found"} subtitle={item?.blurb} />
      <Card><EmptyState title={item ? "This page is on the way" : "There is nothing at this address"} hint={item ? "It is planned in the navigation and the backend app already exists." : undefined} /></Card>
    </>
  );
}

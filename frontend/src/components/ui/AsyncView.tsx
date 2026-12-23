import { Card, EmptyState } from "./primitives";

/** One loading / error shape for every page, so a failed request looks the same everywhere. */
export function AsyncView<T>({ state, children }: { state: { data: T | null; error: string; loading: boolean }; children: (data: T) => React.ReactNode }) {
  if (state.loading && !state.data) return <Card><EmptyState title="Loading…" /></Card>;
  if (state.error) return <Card><EmptyState title="Could not load this page" hint={state.error} /></Card>;
  return state.data ? <>{children(state.data)}</> : null;
}

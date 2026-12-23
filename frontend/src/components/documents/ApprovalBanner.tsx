import { Button } from "@/components/ui/primitives";
import { useSession } from "@/context/SessionProvider";

/** Shown on any document that is waiting for a decision. The maker never sees the buttons (the server enforces it too). */
export function ApprovalBanner({ makerEmail, onDecide }: { makerEmail: string; onDecide: (d: "APPROVED" | "REJECTED" | "RETURNED") => void }) {
  const s = useSession();
  const canDecide = s.can("approve") && s.email !== makerEmail;
  return (
    <div className="mb-4 flex flex-wrap items-center justify-between gap-3 rounded-2xl bg-amber-50 p-4 text-sm text-amber-800">
      <p className="font-semibold">Waiting for approval. Prepared by {makerEmail}.</p>
      {canDecide && <div className="flex gap-2">
        <Button variant="primary" onClick={() => onDecide("APPROVED")}>Approve</Button>
        <Button onClick={() => onDecide("RETURNED")}>Return</Button>
        <Button variant="danger" onClick={() => onDecide("REJECTED")}>Reject</Button>
      </div>}
    </div>
  );
}

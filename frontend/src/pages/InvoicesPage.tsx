import { InvoiceTable } from "@/components/invoices/InvoiceTable";
import { Button } from "@/components/ui/button";

export function InvoicesPage() {
  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold tracking-tight">Invoices</h2>
        <Button>Create New Invoice</Button>
      </div>
      <InvoiceTable />
    </div>
  );
}

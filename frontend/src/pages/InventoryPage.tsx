import { InventoryTable } from "@/components/inventory/InventoryTable";
import { Button } from "@/components/ui/button";

export function InventoryPage() {
  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold tracking-tight">Inventory</h2>
        <Button>Add New Item</Button>
      </div>
      <InventoryTable />
    </div>
  );
}

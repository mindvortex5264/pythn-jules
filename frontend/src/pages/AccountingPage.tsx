import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { LedgerTable } from "@/components/accounting/LedgerTable";

export function AccountingPage() {
  return (
    <div>
      <h2 className="text-3xl font-bold tracking-tight mb-6">Accounting</h2>
      <Tabs defaultValue="income" className="w-full">
        <TabsList>
          <TabsTrigger value="income">Income</TabsTrigger>
          <TabsTrigger value="expenses" disabled>Expenses</TabsTrigger>
          <TabsTrigger value="cash_bank" disabled>Cash & Bank</TabsTrigger>
          <TabsTrigger value="gold_weight" disabled>Gold Weight</TabsTrigger>
        </TabsList>
        <TabsContent value="income">
          <LedgerTable entryType="income" />
        </TabsContent>
        {/* Other ledger contents will go here */}
      </Tabs>
    </div>
  );
}

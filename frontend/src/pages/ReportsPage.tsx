import { SalesChart } from "@/components/dashboard/SalesChart";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

export function ReportsPage() {
  return (
    <div>
      <h2 className="text-3xl font-bold tracking-tight mb-6">Reports & Analytics</h2>
      <div className="grid gap-6">
        <Card>
            <CardHeader>
                <CardTitle>Sales Trend (Last 30 Days)</CardTitle>
            </CardHeader>
            <CardContent>
                <SalesChart />
            </CardContent>
        </Card>
        {/* Other reports can be added here as new cards */}
      </div>
    </div>
  );
}

import { useAuth } from "@/contexts/AuthContext";
import { Button } from "@/components/ui/button";
import { StatCard } from "@/components/dashboard/StatCard";
import { SalesChart } from "@/components/dashboard/SalesChart";
import { useQuery } from "@tanstack/react-query";
import axios from "axios";
import { DollarSign, Package, Users, Activity } from "lucide-react";

interface DashboardStats {
  total_sales: number;
  total_inventory_value: number;
  total_customer_debt: number;
  low_stock_item_count: number;
}

export function DashboardPage() {
  const { logout } = useAuth();

  const { data: stats, isLoading, error } = useQuery<DashboardStats>({
    queryKey: ['dashboardStats'],
    queryFn: async () => {
      const response = await axios.get('/api/reports/dashboard-summary', {
        headers: { Authorization: `Bearer ${localStorage.getItem('token')}` },
      });
      return response.data;
    },
  });

  if (isLoading) return <div>Loading...</div>;
  if (error) return <div>An error has occurred: {error.message}</div>;

  return (
    <div>
      <div className="flex items-center justify-between space-y-2">
        <h2 className="text-3xl font-bold tracking-tight">Dashboard</h2>
        <Button onClick={logout}>Logout</Button>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4 mt-6">
        <StatCard
          title="Total Revenue"
          value={`$${stats?.total_sales.toFixed(2)}`}
          icon={DollarSign}
          description="Total sales from all invoices."
        />
        <StatCard
          title="Inventory Value"
          value={`$${stats?.total_inventory_value.toFixed(2)}`}
          icon={Package}
          description="Total value of current inventory."
        />
        <StatCard
          title="Customer Debt"
          value={`$${stats?.total_customer_debt.toFixed(2)}`}
          icon={Users}
          description="Total outstanding customer debt."
        />
        <StatCard
          title="Low Stock Items"
          value={`${stats?.low_stock_item_count}`}
          icon={Activity}
          description="Items below minimum stock level."
        />
      </div>

      <div className="mt-8">
        <SalesChart />
      </div>
    </div>
  );
}

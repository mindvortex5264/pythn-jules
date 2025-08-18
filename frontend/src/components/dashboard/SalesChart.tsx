import { useQuery } from "@tanstack/react-query";
import axios from "axios";
import { Line } from "react-chartjs-2";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { useMemo } from "react";

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

interface SalesTrendPoint {
    date: string;
    total_sales: number;
}

export function SalesChart() {
    const { data: salesData, isLoading } = useQuery<SalesTrendPoint[]>({
        queryKey: ['salesTrend'],
        queryFn: async () => {
            const today = new Date();
            const thirtyDaysAgo = new Date(today.setDate(today.getDate() - 30));
            const response = await axios.get('/api/reports/sales-trend', {
                headers: { Authorization: `Bearer ${localStorage.getItem('token')}` },
                params: {
                    start_date: thirtyDaysAgo.toISOString().split('T')[0],
                    end_date: new Date().toISOString().split('T')[0],
                }
            });
            return response.data;
        },
    });

    const chartData = useMemo(() => {
        if (!salesData) return { labels: [], datasets: [] };
        return {
            labels: salesData.map(d => d.date),
            datasets: [
                {
                    label: 'Total Sales',
                    data: salesData.map(d => d.total_sales),
                    borderColor: 'hsl(var(--primary))',
                    backgroundColor: 'hsla(var(--primary), 0.5)',
                },
            ],
        };
    }, [salesData]);

    if (isLoading) return <div>Loading Chart...</div>;

    return (
        <div className="h-80 bg-card p-4 rounded-lg">
            <Line data={chartData} options={{ responsive: true, maintainAspectRatio: false }} />
        </div>
    );
}

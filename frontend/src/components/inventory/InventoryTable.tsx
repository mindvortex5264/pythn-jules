import { useQuery } from "@tanstack/react-query";
import axios from "axios";
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";

interface InventoryItem {
    id: string;
    name: string;
    stock_quantity: number;
    sell_price: number;
    // category will be added later
}

export function InventoryTable() {
    const { data: items, isLoading, error } = useQuery<InventoryItem[]>({
        queryKey: ['inventoryItems'],
        queryFn: async () => {
            const response = await axios.get('/api/inventory/items/', {
                headers: { Authorization: `Bearer ${localStorage.getItem('token')}` },
            });
            return response.data;
        },
    });

    if (isLoading) return <div>Loading inventory...</div>;
    if (error) return <div>An error occurred: {error.message}</div>;

    return (
        <Card>
            <CardHeader>
                <CardTitle>Inventory</CardTitle>
                <CardDescription>Manage your products and stock.</CardDescription>
            </CardHeader>
            <CardContent>
                <Table>
                    <TableHeader>
                        <TableRow>
                            <TableHead>Name</TableHead>
                            <TableHead>Stock</TableHead>
                            <TableHead>Price</TableHead>
                            <TableHead>Actions</TableHead>
                        </TableRow>
                    </TableHeader>
                    <TableBody>
                        {items?.map((item) => (
                            <TableRow key={item.id}>
                                <TableCell className="font-medium">{item.name}</TableCell>
                                <TableCell>{item.stock_quantity}</TableCell>
                                <TableCell>${item.sell_price.toFixed(2)}</TableCell>
                                <TableCell>
                                    <Button variant="outline" size="sm">Edit</Button>
                                </TableCell>
                            </TableRow>
                        ))}
                    </TableBody>
                </Table>
            </CardContent>
        </Card>
    );
}

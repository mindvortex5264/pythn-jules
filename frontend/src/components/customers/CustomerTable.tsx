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

interface Customer {
    id: string;
    name: string;
    phone: string | null;
    email: string | null;
    current_debt: number;
}

export function CustomerTable() {
    const { data: customers, isLoading, error } = useQuery<Customer[]>({
        queryKey: ['customers'],
        queryFn: async () => {
            const response = await axios.get('/api/customers/', {
                headers: { Authorization: `Bearer ${localStorage.getItem('token')}` },
            });
            return response.data;
        },
    });

    if (isLoading) return <div>Loading customers...</div>;
    if (error) return <div>An error occurred: {error.message}</div>;

    return (
        <Card>
            <CardHeader>
                <CardTitle>Customers</CardTitle>
                <CardDescription>Manage your customers.</CardDescription>
            </CardHeader>
            <CardContent>
                <Table>
                    <TableHeader>
                        <TableRow>
                            <TableHead>Name</TableHead>
                            <TableHead>Phone</TableHead>
                            <TableHead>Email</TableHead>
                            <TableHead>Debt</TableHead>
                            <TableHead>Actions</TableHead>
                        </TableRow>
                    </TableHeader>
                    <TableBody>
                        {customers?.map((customer) => (
                            <TableRow key={customer.id}>
                                <TableCell className="font-medium">{customer.name}</TableCell>
                                <TableCell>{customer.phone || 'N/A'}</TableCell>
                                <TableCell>{customer.email || 'N/A'}</TableCell>
                                <TableCell>${customer.current_debt.toFixed(2)}</TableCell>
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

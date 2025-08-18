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
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Customer } from "../customers/CustomerTable"; // Assuming a similar interface

interface Invoice {
    id: string;
    invoice_number: string;
    customer: Customer; // This will require expanding the API response later
    customer_id: string;
    total_amount: number;
    status: string;
    created_at: string;
}

export function InvoiceTable() {
    const { data: invoices, isLoading, error } = useQuery<Invoice[]>({
        queryKey: ['invoices'],
        queryFn: async () => {
            const response = await axios.get('/api/invoices/', {
                headers: { Authorization: `Bearer ${localStorage.getItem('token')}` },
            });
            return response.data;
        },
    });

    if (isLoading) return <div>Loading invoices...</div>;
    if (error) return <div>An error occurred: {error.message}</div>;

    return (
        <Card>
            <CardHeader>
                <CardTitle>Invoices</CardTitle>
                <CardDescription>A list of all invoices.</CardDescription>
            </CardHeader>
            <CardContent>
                <Table>
                    <TableHeader>
                        <TableRow>
                            <TableHead>Invoice #</TableHead>
                            <TableHead>Status</TableHead>
                            <TableHead>Customer</TableHead>
                            <TableHead>Date</TableHead>
                            <TableHead>Amount</TableHead>
                        </TableRow>
                    </TableHeader>
                    <TableBody>
                        {invoices?.map((invoice) => (
                            <TableRow key={invoice.id}>
                                <TableCell className="font-medium">{invoice.invoice_number}</TableCell>
                                <TableCell><Badge variant="outline">{invoice.status}</Badge></TableCell>
                                <TableCell>{invoice.customer_id}</TableCell> {/* Placeholder */}
                                <TableCell>{new Date(invoice.created_at).toLocaleDateString()}</TableCell>
                                <TableCell>${invoice.total_amount.toFixed(2)}</TableCell>
                            </TableRow>
                        ))}
                    </TableBody>
                </Table>
            </CardContent>
        </Card>
    );
}

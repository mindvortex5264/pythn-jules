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

interface AccountingEntry {
    id: string;
    transaction_date: string;
    description: string;
    amount: number | null;
    weight_grams: number | null;
}

interface LedgerTableProps {
    entryType: 'income' | 'expense' | 'cash' | 'bank' | 'gold_weight';
}

export function LedgerTable({ entryType }: LedgerTableProps) {
    const { data: entries, isLoading, error } = useQuery<AccountingEntry[]>({
        queryKey: ['ledger', entryType],
        queryFn: async () => {
            const response = await axios.get(`/api/accounting/ledger/${entryType}`, {
                headers: { Authorization: `Bearer ${localStorage.getItem('token')}` },
            });
            return response.data;
        },
    });

    if (isLoading) return <div>Loading {entryType} ledger...</div>;
    if (error) return <div>An error occurred: {error.message}</div>;

    return (
        <Table>
            <TableHeader>
                <TableRow>
                    <TableHead>Date</TableHead>
                    <TableHead>Description</TableHead>
                    <TableHead className="text-right">Amount</TableHead>
                </TableRow>
            </TableHeader>
            <TableBody>
                {entries?.map((entry) => (
                    <TableRow key={entry.id}>
                        <TableCell>{new Date(entry.transaction_date).toLocaleDateString()}</TableCell>
                        <TableCell>{entry.description}</TableCell>
                        <TableCell className="text-right">
                            {entry.amount ? `$${entry.amount.toFixed(2)}` : '-'}
                        </TableCell>
                    </TableRow>
                ))}
            </TableBody>
        </Table>
    );
}

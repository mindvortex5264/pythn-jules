import { useMutation } from "@tanstack/react-query";
import axios from "axios";
import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea"; // I will need to create this component

interface SmsData {
    customer_id: string;
    message: string;
}

async function sendSms(data: SmsData) {
    const response = await axios.post('/api/sms/send', data, {
        headers: { Authorization: `Bearer ${localStorage.getItem('token')}` },
    });
    return response.data;
}

export function SmsForm() {
    const [customerId, setCustomerId] = useState('');
    const [message, setMessage] = useState('');
    const [result, setResult] = useState('');

    const mutation = useMutation({
        mutationFn: sendSms,
        onSuccess: (data) => {
            setResult(`Success: ${data.detail} (ID: ${data.gateway_response.message_id})`);
        },
        onError: (error: any) => {
            setResult(`Error: ${error.response?.data?.detail || error.message}`);
        },
    });

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();
        setResult('');
        mutation.mutate({ customer_id: customerId, message });
    };

    return (
        <Card>
            <CardHeader>
                <CardTitle>Send SMS</CardTitle>
                <CardDescription>Send a promotional message or a reminder to a customer.</CardDescription>
            </CardHeader>
            <form onSubmit={handleSubmit}>
                <CardContent className="space-y-4">
                    <div className="space-y-2">
                        <Label htmlFor="customer_id">Customer ID</Label>
                        <Input id="customer_id" placeholder="Enter customer UUID" value={customerId} onChange={(e) => setCustomerId(e.target.value)} required />
                    </div>
                    <div className="space-y-2">
                        <Label htmlFor="message">Message</Label>
                        <Textarea id="message" placeholder="Enter your message" value={message} onChange={(e) => setMessage(e.target.value)} required />
                    </div>
                    <Button type="submit" disabled={mutation.isPending}>
                        {mutation.isPending ? "Sending..." : "Send SMS"}
                    </Button>
                    {result && <p className="text-sm text-muted-foreground pt-4">{result}</p>}
                </CardContent>
            </form>
        </Card>
    );
}

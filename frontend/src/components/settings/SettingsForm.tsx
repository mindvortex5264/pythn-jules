import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import axios from "axios";
import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { useToast } from "@/hooks/use-toast";

interface SettingsData {
    company_name?: string;
    company_address?: string;
    default_profit_percentage?: number;
    // Add other fields as needed
}

async function fetchSettings(): Promise<SettingsData> {
    const response = await axios.get('/api/settings/', {
        headers: { Authorization: `Bearer ${localStorage.getItem('token')}` },
    });
    return response.data;
}

async function updateSettings(data: SettingsData): Promise<SettingsData> {
    const response = await axios.put('/api/settings/', data, {
        headers: { Authorization: `Bearer ${localStorage.getItem('token')}` },
    });
    return response.data;
}

export function SettingsForm() {
    const queryClient = useQueryClient();
    const { toast } = useToast();
    const [formData, setFormData] = useState<SettingsData>({});

    const { data: settings, isLoading } = useQuery<SettingsData>({
        queryKey: ['settings'],
        queryFn: fetchSettings,
    });

    const mutation = useMutation({
        mutationFn: updateSettings,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ['settings'] });
            toast({
                title: "Settings Updated",
                description: "Your company settings have been saved successfully.",
            })
        },
    });

    useEffect(() => {
        if (settings) {
            setFormData(settings);
        }
    }, [settings]);

    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { id, value } = e.target;
        setFormData(prev => ({ ...prev, [id]: value }));
    };

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();
        mutation.mutate(formData);
    };

    if (isLoading) return <div>Loading settings...</div>;

    return (
        <Card>
            <CardHeader>
                <CardTitle>Company Settings</CardTitle>
                <CardDescription>Update your company profile and default settings.</CardDescription>
            </CardHeader>
            <form onSubmit={handleSubmit}>
                <CardContent className="space-y-4">
                    <div className="space-y-2">
                        <Label htmlFor="company_name">Company Name</Label>
                        <Input id="company_name" value={formData.company_name || ''} onChange={handleInputChange} />
                    </div>
                    <div className="space-y-2">
                        <Label htmlFor="default_profit_percentage">Default Profit %</Label>
                        <Input id="default_profit_percentage" type="number" value={formData.default_profit_percentage || ''} onChange={handleInputChange} />
                    </div>
                    <Button type="submit" disabled={mutation.isPending}>
                        {mutation.isPending ? "Saving..." : "Save Settings"}
                    </Button>
                </CardContent>
            </form>
        </Card>
    );
}

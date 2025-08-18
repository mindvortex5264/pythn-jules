import { SmsForm } from "@/components/sms/SmsForm";

export function SmsPage() {
  return (
    <div>
      <h2 className="text-3xl font-bold tracking-tight mb-6">SMS Notifications</h2>
      <div className="grid gap-6">
        <SmsForm />
      </div>
    </div>
  );
}

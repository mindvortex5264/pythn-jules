import { SettingsForm } from "@/components/settings/SettingsForm";

export function SettingsPage() {
  return (
    <div>
      <h2 className="text-3xl font-bold tracking-tight mb-6">Settings</h2>
      <div className="grid gap-6">
        <SettingsForm />
        {/* Other settings components like Role Management could go here */}
      </div>
    </div>
  );
}

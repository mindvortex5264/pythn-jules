import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { AuthProvider } from './contexts/AuthContext';
import { LoginPage } from './pages/Login';
import { RegisterPage } from './pages/RegisterPage';
import { DashboardPage } from './pages/Dashboard';
import { InventoryPage } from './pages/InventoryPage';
import { CustomerPage } from './pages/CustomerPage';
import { InvoicesPage } from './pages/InvoicesPage';
import { AccountingPage } from './pages/AccountingPage';
import { ReportsPage } from './pages/ReportsPage';
import { SettingsPage } from './pages/SettingsPage';
import { SmsPage } from './pages/SmsPage';
import ProtectedRoute from './components/ProtectedRoute';
import { MainLayout } from './components/layout/MainLayout';

const queryClient = new QueryClient();

import { Toaster } from './components/ui/toaster';

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <AuthProvider>
        <Router>
          <Routes>
            <Route path="/login" element={<LoginPage />} />
            <Route path="/register" element={<RegisterPage />} />
            <Route element={<ProtectedRoute />}>
              <Route element={<MainLayout />}>
                <Route path="/" element={<DashboardPage />} />
                <Route path="/inventory" element={<InventoryPage />} />
                <Route path="/customers" element={<CustomerPage />} />
                <Route path="/invoices" element={<InvoicesPage />} />
                <Route path="/accounting" element={<AccountingPage />} />
                <Route path="/reports" element={<ReportsPage />} />
                <Route path="/settings" element={<SettingsPage />} />
                <Route path="/sms" element={<SmsPage />} />
                {/* Other protected routes will go here */}
              </Route>
            </Route>
          </Routes>
        </Router>
        <Toaster />
      </AuthProvider>
    </QueryClientProvider>
  );
}

export default App;

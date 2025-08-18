import { NavLink } from "react-router-dom";
import { Home, ShoppingCart, Users, LineChart, Package, Settings, Landmark, MessageSquare } from "lucide-react";

const navLinks = [
    { to: "/", label: "Dashboard", icon: Home },
    { to: "/inventory", label: "Inventory", icon: Package },
    { to: "/invoices", label: "Invoices", icon: ShoppingCart },
    { to: "/customers", label: "Customers", icon: Users },
    { to: "/accounting", label: "Accounting", icon: Landmark },
    { to: "/reports", label: "Reports", icon: LineChart },
    { to: "/sms", label: "SMS", icon: MessageSquare },
    { to: "/settings", label: "Settings", icon: Settings },
]

export function Sidebar() {
    return (
        <div className="hidden border-r bg-muted/40 md:block">
            <div className="flex h-full max-h-screen flex-col gap-2">
                <div className="flex h-14 items-center border-b px-4 lg:h-[60px] lg:px-6">
                    <NavLink to="/" className="flex items-center gap-2 font-semibold">
                        {/* <Package2 className="h-6 w-6" /> */}
                        <span>Gold Shop</span>
                    </NavLink>
                </div>
                <div className="flex-1">
                    <nav className="grid items-start px-2 text-sm font-medium lg:px-4">
                        {navLinks.map((link) => (
                            <NavLink
                                key={link.to}
                                to={link.to}
                                className={({ isActive }) =>
                                    `flex items-center gap-3 rounded-lg px-3 py-2 text-muted-foreground transition-all hover:text-primary ${
                                    isActive ? "bg-muted text-primary" : ""
                                    }`
                                }
                            >
                                <link.icon className="h-4 w-4" />
                                {link.label}
                            </NavLink>
                        ))}
                    </nav>
                </div>
            </div>
        </div>
    )
}

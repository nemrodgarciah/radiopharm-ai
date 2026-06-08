"use client";

import Link from "next/link";
import { FlaskConical, Search, Beaker, Repeat, Route, FileText, Workflow } from "lucide-react";
import { ThemeToggle } from "@/components/theme-toggle";

const navItems = [
  { href: "/literature", label: "Literature", icon: Search },
  { href: "/targets", label: "Targets", icon: FlaskConical },
  { href: "/chelators", label: "Chelators", icon: Beaker },
  { href: "/repurpose", label: "Repurpose", icon: Repeat },
  { href: "/synthesize", label: "Synthesize", icon: Route },
  { href: "/blueprints", label: "Blueprints", icon: FileText },
  { href: "/pipeline", label: "Pipeline", icon: Workflow },
];

export function Navbar() {
  return (
    <header className="sticky top-0 z-50 w-full border-b bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
      <div className="flex h-14 items-center px-4 gap-4">
        <Link href="/" className="flex items-center gap-2 font-semibold text-lg">
          <FlaskConical className="h-5 w-5 text-primary" />
          <span>Radiopharm AI</span>
        </Link>
        <nav className="flex items-center gap-1 ml-6">
          {navItems.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              className="flex items-center gap-1.5 px-3 py-1.5 text-sm rounded-md text-muted-foreground hover:text-foreground hover:bg-accent transition-colors"
            >
              <item.icon className="h-4 w-4" />
              {item.label}
            </Link>
          ))}
        </nav>
        <div className="ml-auto flex items-center gap-2">
          <ThemeToggle />
        </div>
      </div>
    </header>
  );
}

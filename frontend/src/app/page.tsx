import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import Link from "next/link";
import { Search, FlaskConical, Beaker, Route, Workflow, FileText } from "lucide-react";

const modules = [
  { title: "Literature Search", desc: "Ingest and search radiopharma literature", icon: Search, href: "/literature" },
  { title: "Target Browser", desc: "Explore cancer targets and theranostic pairs", icon: FlaskConical, href: "/targets" },
  { title: "Chelator Studio", desc: "Browse and design novel chelators", icon: Beaker, href: "/chelators" },
  { title: "Synthesis Planner", desc: "Plan synthetic routes for candidates", icon: Route, href: "/synthesize" },
  { title: "Full Pipeline", desc: "End-to-end workflow wizard", icon: Workflow, href: "/pipeline" },
  { title: "Blueprints", desc: "View and download blueprint reports", icon: FileText, href: "/blueprints" },
];

export default function Home() {
  return (
    <div className="space-y-8">
      <div className="space-y-2">
        <h1 className="text-3xl font-bold tracking-tight">Radiopharm AI</h1>
        <p className="text-muted-foreground text-lg">
          Accelerate radiopharmaceutical discovery from target to blueprint.
        </p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {modules.map((m) => (
          <Link key={m.href} href={m.href}>
            <Card className="h-full transition-colors hover:border-primary/50">
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <m.icon className="h-5 w-5 text-primary" />
                  {m.title}
                </CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground">{m.desc}</p>
              </CardContent>
            </Card>
          </Link>
        ))}
      </div>
    </div>
  );
}

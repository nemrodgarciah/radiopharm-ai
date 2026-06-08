"use client";

import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";

export default function ChelatorsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Chelator / Linker Design Studio</h1>
        <p className="text-muted-foreground">Browse and design novel chelators for your isotope</p>
      </div>
      <Card>
        <CardHeader><CardTitle>Known Chelators</CardTitle></CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground">Chelator library coming in Phase 3.</p>
        </CardContent>
      </Card>
    </div>
  );
}

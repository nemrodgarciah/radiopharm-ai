"use client";

import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";

export default function SynthesizePage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Synthetic Route Planner</h1>
        <p className="text-muted-foreground">Plan retrosynthetic routes for radiopharmaceutical candidates</p>
      </div>
      <Card>
        <CardHeader><CardTitle>Route Planning</CardTitle></CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground">Synthesis planner coming in Phase 3.</p>
        </CardContent>
      </Card>
    </div>
  );
}

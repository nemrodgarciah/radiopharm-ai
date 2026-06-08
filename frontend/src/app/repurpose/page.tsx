"use client";

import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";

export default function RepurposePage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Drug Repurposing Engine</h1>
        <p className="text-muted-foreground">Find repurposing candidates for theranostic applications</p>
      </div>
      <Card>
        <CardHeader><CardTitle>Search Candidates</CardTitle></CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground">Repurposing engine coming in Phase 3.</p>
        </CardContent>
      </Card>
    </div>
  );
}

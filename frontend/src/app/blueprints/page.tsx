"use client";

import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";

export default function BlueprintsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Blueprint Library</h1>
        <p className="text-muted-foreground">Saved workflow blueprints and reports</p>
      </div>
      <Card>
        <CardHeader><CardTitle>Blueprints</CardTitle></CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground">No blueprints yet. Run a pipeline to generate one.</p>
        </CardContent>
      </Card>
    </div>
  );
}

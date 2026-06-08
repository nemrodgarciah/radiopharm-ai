"use client";

import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

export default function PipelinePage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Workflow Pipeline</h1>
        <p className="text-muted-foreground">End-to-end guided workflow: target to blueprint</p>
      </div>
      <Card>
        <CardHeader><CardTitle>Start New Pipeline</CardTitle></CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground mb-4">
            Select a target and walk through literature search, theranostic matching, chelator design, and blueprint generation.
          </p>
          <Button>New Workflow</Button>
        </CardContent>
      </Card>
    </div>
  );
}

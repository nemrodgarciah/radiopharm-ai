"use client";

import { useState } from "react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

export default function TargetsPage() {
  const [query, setQuery] = useState("");

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Target Browser</h1>
        <p className="text-muted-foreground">Search cancer targets and theranostic pairs</p>
      </div>
      <div className="flex gap-2">
        <input
          className="flex h-9 w-full max-w-sm rounded-md border border-input bg-background px-3 py-1 text-sm shadow-sm"
          placeholder="Search by name, gene, or cancer type..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
        <Button>Search</Button>
      </div>
      <Card>
        <CardHeader><CardTitle>Results</CardTitle></CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground">Search for a target to see results.</p>
        </CardContent>
      </Card>
    </div>
  );
}

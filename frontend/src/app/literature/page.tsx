"use client";

import { useState } from "react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

export default function LiteraturePage() {
  const [url, setUrl] = useState("");
  const [query, setQuery] = useState("");

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Literature Intelligence</h1>
        <p className="text-muted-foreground">Ingest papers and search radiopharma literature</p>
      </div>
      <Card>
        <CardHeader><CardTitle>Ingest Paper</CardTitle></CardHeader>
        <CardContent>
          <div className="flex gap-2">
            <input
              className="flex h-9 w-full max-w-lg rounded-md border border-input bg-background px-3 py-1 text-sm shadow-sm"
              placeholder="PubMed DOI or arXiv ID..."
              value={url}
              onChange={(e) => setUrl(e.target.value)}
            />
            <Button>Ingest</Button>
          </div>
        </CardContent>
      </Card>
      <Card>
        <CardHeader><CardTitle>Search</CardTitle></CardHeader>
        <CardContent>
          <div className="flex gap-2">
            <input
              className="flex h-9 w-full max-w-sm rounded-md border border-input bg-background px-3 py-1 text-sm shadow-sm"
              placeholder="Search literature..."
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
            <Button variant="secondary">Search</Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}

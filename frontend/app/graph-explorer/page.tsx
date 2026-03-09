"use client";

import { useState, useEffect } from "react";
import Link from "next/link";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

type GraphExplore = {
  nodes: Record<string, unknown>[];
  relationships: Record<string, unknown>[];
  metadata: Record<string, unknown>;
};

export default function GraphExplorerPage() {
  const [data, setData] = useState<GraphExplore | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    fetch(`${API_BASE}/graph/explore`)
      .then((res) => (res.ok ? res.json() : Promise.reject(new Error("Failed"))))
      .then((d) => { if (!cancelled) setData(d); })
      .catch(() => { if (!cancelled) setError("Request failed"); })
      .finally(() => { if (!cancelled) setLoading(false); });
    return () => { cancelled = true; };
  }, []);

  return (
    <main className="min-h-screen bg-white px-6 py-10">
      <div className="mx-auto max-w-4xl">
        <p className="text-sm text-slate">
          <Link href="/" className="text-accent hover:underline">Dashboard</Link>
          {" / "}Graph Explorer
        </p>
        <h1 className="mt-2 text-2xl font-semibold text-ink">Graph Explorer</h1>
        <p className="mt-1 text-slate">Nodes, relationships, and metadata from the research graph.</p>

        {loading && <p className="mt-6 text-slate">Loading…</p>}
        {error && <p className="mt-6 text-red-600">{error}</p>}
        {data && (
          <div className="mt-6 rounded-2xl border border-mist p-6">
            <pre className="max-h-[70vh] overflow-auto text-sm text-slate">
              {JSON.stringify(data, null, 2)}
            </pre>
          </div>
        )}
      </div>
    </main>
  );
}

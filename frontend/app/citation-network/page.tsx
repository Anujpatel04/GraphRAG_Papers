"use client";

import { useState } from "react";
import Link from "next/link";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

type CitationNetwork = {
  paper_id: string;
  citing_papers: { id: string; title?: string; year?: number }[];
  referenced_papers: { id: string; title?: string; year?: number }[];
  citation_graph_depth: number;
};

export default function CitationNetworkPage() {
  const [paperId, setPaperId] = useState("");
  const [data, setData] = useState<CitationNetwork | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!paperId.trim()) return;
    setLoading(true);
    setError(null);
    setData(null);
    try {
      const res = await fetch(
        `${API_BASE}/citations/${encodeURIComponent(paperId.trim())}`
      );
      if (!res.ok) throw new Error("Request failed");
      const json: CitationNetwork = await res.json();
      setData(json);
    } catch {
      setError("Request failed.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-white px-6 py-10">
      <div className="mx-auto max-w-3xl">
        <p className="text-sm text-slate">
          <Link href="/" className="text-accent hover:underline">Dashboard</Link>
          {" / "}Citation Network
        </p>
        <h1 className="mt-2 text-2xl font-semibold text-ink">Citation Network Explorer</h1>
        <p className="mt-1 text-slate">Retrieve citing and referenced papers for a given paper ID.</p>

        <form onSubmit={handleSubmit} className="mt-6 rounded-2xl border border-mist p-6">
          <label className="block text-sm font-medium text-ink">Paper ID</label>
          <input
            value={paperId}
            onChange={(e) => setPaperId(e.target.value)}
            placeholder="e.g. 2301.12345"
            className="mt-2 w-full rounded-xl border border-mist px-4 py-3 focus:border-accent focus:outline-none"
          />
          <button
            type="submit"
            disabled={loading || !paperId.trim()}
            className="mt-4 rounded-xl bg-accent px-6 py-3 text-white disabled:opacity-50"
          >
            {loading ? "Loading…" : "Get citations"}
          </button>
          {error && <p className="mt-4 text-sm text-red-600">{error}</p>}
        </form>

        {data && (
          <div className="mt-8 rounded-2xl border border-mist p-6">
            <h2 className="text-lg font-semibold text-ink">Result</h2>
            <p className="mt-2 text-sm text-slate">Paper ID: {data.paper_id} · Depth: {data.citation_graph_depth}</p>
            <div className="mt-4 grid gap-4 sm:grid-cols-2">
              <div>
                <h3 className="font-medium text-ink">Citing papers</h3>
                <ul className="mt-2 list-inside list-disc text-sm text-slate">
                  {data.citing_papers.length === 0
                    ? "None"
                    : data.citing_papers.map((p) => (
                        <li key={p.id}>{p.title || p.id}</li>
                      ))}
                </ul>
              </div>
              <div>
                <h3 className="font-medium text-ink">Referenced papers</h3>
                <ul className="mt-2 list-inside list-disc text-sm text-slate">
                  {data.referenced_papers.length === 0
                    ? "None"
                    : data.referenced_papers.map((p) => (
                        <li key={p.id}>{p.title || p.id}</li>
                      ))}
                </ul>
              </div>
            </div>
            <pre className="mt-6 max-h-64 overflow-auto rounded bg-slate/5 p-4 text-xs text-slate">
              {JSON.stringify(data, null, 2)}
            </pre>
          </div>
        )}
      </div>
    </main>
  );
}

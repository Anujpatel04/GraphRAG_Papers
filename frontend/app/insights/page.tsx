"use client";

import { useState } from "react";
import Link from "next/link";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

type Insights = {
  paper_id: string;
  methods: string[];
  datasets: string[];
  key_contributions: string[];
};

export default function InsightsPage() {
  const [paperId, setPaperId] = useState("");
  const [data, setData] = useState<Insights | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!paperId.trim()) return;
    setLoading(true);
    setError(null);
    setData(null);
    try {
      const res = await fetch(`${API_BASE}/insights`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ paper_id: paperId.trim() }),
      });
      if (!res.ok) throw new Error("Request failed");
      const json: Insights = await res.json();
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
          {" / "}Paper Insights
        </p>
        <h1 className="mt-2 text-2xl font-semibold text-ink">Paper Insight Extraction</h1>
        <p className="mt-1 text-slate">Structured methods, datasets, and key contributions from paper abstracts.</p>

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
            {loading ? "Extracting…" : "Extract insights"}
          </button>
          {error && <p className="mt-4 text-sm text-red-600">{error}</p>}
        </form>

        {data && (
          <div className="mt-8 rounded-2xl border border-mist p-6">
            <h2 className="text-lg font-semibold text-ink">Paper: {data.paper_id}</h2>
            <div className="mt-4 space-y-4">
              <div>
                <h3 className="font-medium text-ink">Methods</h3>
                <ul className="mt-1 list-inside list-disc text-sm text-slate">
                  {data.methods.length ? data.methods.map((m, i) => <li key={i}>{m}</li>) : "—"}
                </ul>
              </div>
              <div>
                <h3 className="font-medium text-ink">Datasets</h3>
                <ul className="mt-1 list-inside list-disc text-sm text-slate">
                  {data.datasets.length ? data.datasets.map((d, i) => <li key={i}>{d}</li>) : "—"}
                </ul>
              </div>
              <div>
                <h3 className="font-medium text-ink">Key contributions</h3>
                <ul className="mt-1 list-inside list-disc text-sm text-slate">
                  {data.key_contributions.length
                    ? data.key_contributions.map((c, i) => <li key={i}>{c}</li>)
                    : "—"}
                </ul>
              </div>
            </div>
            <pre className="mt-6 max-h-48 overflow-auto rounded bg-slate/5 p-4 text-xs text-slate">
              {JSON.stringify(data, null, 2)}
            </pre>
          </div>
        )}
      </div>
    </main>
  );
}

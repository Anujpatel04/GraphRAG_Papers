"use client";

import { useState } from "react";
import Link from "next/link";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

type TimelineEntry = { year: number; paper: string };
type TimelineResponse = { topic: string; entries: TimelineEntry[] };

export default function TimelinePage() {
  const [topic, setTopic] = useState("graph neural networks");
  const [data, setData] = useState<TimelineResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!topic.trim()) return;
    setLoading(true);
    setError(null);
    setData(null);
    try {
      const res = await fetch(
        `${API_BASE}/timeline/${encodeURIComponent(topic.trim())}`
      );
      if (!res.ok) throw new Error("Request failed");
      const json: TimelineResponse = await res.json();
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
          {" / "}Research Timeline
        </p>
        <h1 className="mt-2 text-2xl font-semibold text-ink">Research Timeline Generator</h1>
        <p className="mt-1 text-slate">Chronological evolution of a research topic.</p>

        <form onSubmit={handleSubmit} className="mt-6 rounded-2xl border border-mist p-6">
          <label className="block text-sm font-medium text-ink">Topic</label>
          <input
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="e.g. graph neural networks"
            className="mt-2 w-full rounded-xl border border-mist px-4 py-3 focus:border-accent focus:outline-none"
          />
          <button
            type="submit"
            disabled={loading || !topic.trim()}
            className="mt-4 rounded-xl bg-accent px-6 py-3 text-white disabled:opacity-50"
          >
            {loading ? "Loading…" : "Get timeline"}
          </button>
          {error && <p className="mt-4 text-sm text-red-600">{error}</p>}
        </form>

        {data && (
          <div className="mt-8 rounded-2xl border border-mist p-6">
            <h2 className="text-lg font-semibold text-ink">Topic: {data.topic}</h2>
            <div className="mt-4 overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-mist">
                    <th className="py-2 text-left font-medium text-ink">Year</th>
                    <th className="py-2 text-left font-medium text-ink">Paper</th>
                  </tr>
                </thead>
                <tbody>
                  {data.entries.map((e, i) => (
                    <tr key={i} className="border-b border-mist/60">
                      <td className="py-2 text-slate">{e.year}</td>
                      <td className="py-2 text-slate">{e.paper}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            {data.entries.length === 0 && (
              <p className="mt-4 text-sm text-slate">No papers found for this topic.</p>
            )}
            <pre className="mt-6 max-h-48 overflow-auto rounded bg-slate/5 p-4 text-xs text-slate">
              {JSON.stringify(data, null, 2)}
            </pre>
          </div>
        )}
      </div>
    </main>
  );
}

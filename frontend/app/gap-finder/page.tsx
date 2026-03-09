"use client";

import { useState } from "react";
import Link from "next/link";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

type GapsResponse = {
  topic: string;
  gaps: string[];
};

export default function GapFinderPage() {
  const [topic, setTopic] = useState("Graph RAG");
  const [data, setData] = useState<GapsResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!topic.trim()) return;
    setLoading(true);
    setError(null);
    setData(null);
    try {
      const res = await fetch(`${API_BASE}/gaps`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic: topic.trim() }),
      });
      if (!res.ok) throw new Error("Request failed");
      const json: GapsResponse = await res.json();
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
          {" / "}Research Gap Finder
        </p>
        <h1 className="mt-2 text-2xl font-semibold text-ink">Research Gap Finder</h1>
        <p className="mt-1 text-slate">Identify underexplored areas in a research topic.</p>

        <form onSubmit={handleSubmit} className="mt-6 rounded-2xl border border-mist p-6">
          <label className="block text-sm font-medium text-ink">Topic</label>
          <input
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="e.g. Graph RAG"
            className="mt-2 w-full rounded-xl border border-mist px-4 py-3 focus:border-accent focus:outline-none"
          />
          <button
            type="submit"
            disabled={loading || !topic.trim()}
            className="mt-4 rounded-xl bg-accent px-6 py-3 text-white disabled:opacity-50"
          >
            {loading ? "Analyzing…" : "Find gaps"}
          </button>
          {error && <p className="mt-4 text-sm text-red-600">{error}</p>}
        </form>

        {data && (
          <div className="mt-8 rounded-2xl border border-mist p-6">
            <h2 className="text-lg font-semibold text-ink">Topic: {data.topic}</h2>
            <h3 className="mt-4 font-medium text-ink">Potential research gaps</h3>
            <ul className="mt-2 list-inside list-disc space-y-1 text-sm text-slate">
              {data.gaps.length ? data.gaps.map((g, i) => <li key={i}>{g}</li>) : "None identified."}
            </ul>
            <pre className="mt-6 max-h-48 overflow-auto rounded bg-slate/5 p-4 text-xs text-slate">
              {JSON.stringify(data, null, 2)}
            </pre>
          </div>
        )}
      </div>
    </main>
  );
}

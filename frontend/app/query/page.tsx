"use client";

import { useState } from "react";
import Link from "next/link";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

type Paper = {
  id: string;
  title: string;
  year: number;
  abstract: string;
  authors: string[];
  topics: string[];
};

type QueryResponse = {
  answer: string;
  papers: Paper[];
  fallback?: boolean;
  fallback_reason?: string | null;
};

export default function QueryPage() {
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<QueryResponse | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!question.trim() || question.trim().length < 3) return;
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const res = await fetch(`${API_BASE}/query`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: question.trim() }),
      });
      if (!res.ok) throw new Error("Request failed");
      const data: QueryResponse = await res.json();
      setResult(data);
    } catch {
      setError("Request failed. Check backend.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-white px-6 py-10">
      <div className="mx-auto max-w-3xl">
        <p className="text-sm text-slate">
          <Link href="/" className="text-accent hover:underline">Dashboard</Link>
          {" / "}Ask Research Question
        </p>
        <h1 className="mt-2 text-2xl font-semibold text-ink">Graph-RAG Question Answering</h1>
        <p className="mt-1 text-slate">Answer research questions using graph traversal and LLM synthesis.</p>

        <form onSubmit={handleSubmit} className="mt-6 rounded-2xl border border-mist bg-white p-6 shadow-soft">
          <label className="block text-sm font-medium text-ink">Question</label>
          <input
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="e.g., Explain Graph RAG architectures"
            className="mt-2 w-full rounded-xl border border-mist px-4 py-3 focus:border-accent focus:outline-none"
          />
          <button
            type="submit"
            disabled={loading || question.trim().length < 3}
            className="mt-4 rounded-xl bg-accent px-6 py-3 text-white disabled:opacity-50"
          >
            {loading ? "Searching…" : "Submit"}
          </button>
          {error && <p className="mt-4 text-sm text-red-600">{error}</p>}
        </form>

        {result && (
          <div className="mt-8 space-y-6">
            {result.fallback && result.fallback_reason && (
              <div className="rounded-xl border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-800">
                {result.fallback_reason}
              </div>
            )}
            <div className="rounded-2xl border border-mist p-6">
              <h2 className="text-lg font-semibold text-ink">Answer</h2>
              <p className="mt-3 whitespace-pre-line text-slate">{result.answer}</p>
            </div>
            <div className="rounded-2xl border border-mist p-6">
              <h2 className="text-lg font-semibold text-ink">Referenced Papers</h2>
              <pre className="mt-3 max-h-96 overflow-auto rounded bg-slate/5 p-4 text-sm text-slate">
                {JSON.stringify(result.papers, null, 2)}
              </pre>
            </div>
          </div>
        )}
      </div>
    </main>
  );
}

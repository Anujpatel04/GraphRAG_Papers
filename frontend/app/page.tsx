"use client";

import Link from "next/link";

const sections = [
  {
    title: "Research Assistant",
    links: [{ label: "Ask Research Question", href: "/query" }],
  },
  {
    title: "Graph Exploration",
    links: [
      { label: "Graph Explorer", href: "/graph-explorer" },
      { label: "Citation Network", href: "/citation-network" },
    ],
  },
  {
    title: "Research Analytics",
    links: [
      { label: "Research Trends", href: "/research-trends" },
      { label: "Research Timeline", href: "/timeline" },
    ],
  },
  {
    title: "Knowledge Discovery",
    links: [
      { label: "Paper Insights", href: "/insights" },
      { label: "Research Gap Finder", href: "/gap-finder" },
    ],
  },
  {
    title: "Recommendations",
    links: [{ label: "Paper Recommender", href: "/recommendations" }],
  },
];

export default function Dashboard() {
  return (
    <main className="min-h-screen bg-white px-6 py-12">
      <div className="mx-auto max-w-4xl">
        <header className="mb-12">
          <h1 className="text-3xl font-semibold text-ink">
            Graph-RAG Research Intelligence Platform
          </h1>
          <p className="mt-2 text-slate">
            Modular research tools built on the graph database and LLM reasoning.
          </p>
        </header>

        <div className="grid gap-8 sm:grid-cols-2">
          {sections.map((section) => (
            <section
              key={section.title}
              className="rounded-2xl border border-mist bg-white p-6 shadow-soft"
            >
              <h2 className="text-lg font-semibold text-ink">{section.title}</h2>
              <ul className="mt-4 space-y-2">
                {section.links.map((link) => (
                  <li key={link.href}>
                    <Link
                      href={link.href}
                      className="text-accent hover:underline"
                    >
                      {link.label}
                    </Link>
                  </li>
                ))}
              </ul>
            </section>
          ))}
        </div>

        <p className="mt-10 text-sm text-slate">
          <Link href="/" className="text-accent hover:underline">
            Home
          </Link>
          {" · "}
          API: {process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000"}
        </p>
      </div>
    </main>
  );
}

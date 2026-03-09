import "./globals.css";
import type { ReactNode } from "react";

export const metadata = {
  title: "Graph-RAG Research Intelligence Platform",
  description: "Modular research tools on graph database and LLM reasoning",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="min-h-screen bg-white">
          {children}
        </div>
      </body>
    </html>
  );
}

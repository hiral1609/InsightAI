import React, { useCallback, useEffect, useState } from "react";
import { Bot, Lightbulb, Send, Sparkles } from "lucide-react";
import {
  Bar, BarChart, CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from "recharts";
import { CardSkeleton, EmptyDatasetState, ErrorState } from "../components/ui/Common";
import { useDatasets } from "../hooks/useDataset";
import { api, getErrorMessage } from "../services/api";
import type { ChatResponse, InsightsResponse } from "../types";

const SUGGESTED_QUESTIONS = [
  "What was my total revenue?",
  "Which product generated the highest profit?",
  "Show me the monthly sales trend.",
  "Which customers should I target?",
  "Predict next month's sales.",
  "What are my biggest business risks?",
];

interface ChatMessage {
  role: "user" | "assistant";
  text: string;
  chart?: {
    type: string;
    title?: string | null;
    data: Array<Record<string, unknown>>;
  };
}

export default function InsightsChatPage() {
  const { activeDataset, loadDemoDataset } = useDatasets();
  const [insights, setInsights] = useState<InsightsResponse | null>(null);
  const [loadingInsights, setLoadingInsights] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [asking, setAsking] = useState(false);

  const loadInsights = useCallback(async () => {
    if (!activeDataset) return;
    setLoadingInsights(true);
    setError(null);
    try {
      const res = await api.post<InsightsResponse>(`/insights/${activeDataset.id}`);
      setInsights(res.data);
    } catch (err) {
      setError(getErrorMessage(err));
    } finally {
      setLoadingInsights(false);
    }
  }, [activeDataset]);

  useEffect(() => {
    setMessages([]);
    loadInsights();
  }, [loadInsights]);

  const askQuestion = async (questionText: string) => {
    if (!activeDataset || !questionText.trim() || asking) return;
    const q = questionText.trim();
    setMessages((prev) => [...prev, { role: "user", text: q }]);
    setInput("");
    setAsking(true);

    try {
      const { data } = await api.post<ChatResponse>(`/chat/${activeDataset.id}`, { question: q });
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: data.answer,
          chart:
            data.data_points && data.data_points.length > 0 && data.chart_type
              ? { type: data.chart_type, title: data.chart_title, data: data.data_points }
              : undefined,
        },
      ]);
    } catch (err) {
      setMessages((prev) => [...prev, { role: "assistant", text: `Error: ${getErrorMessage(err)}` }]);
    } finally {
      setAsking(false);
    }
  };

  if (!activeDataset) {
    return (
      <EmptyDatasetState
        accent="cyan"
        icon={<Bot className="w-7 h-7" />}
        badge="Pandas-Grounded Conversational AI"
        title="Ask InsightAI — Chat With Verified Numbers"
        description="Select or upload a dataset to generate automated executive summaries and ask plain-English questions backed deterministically by Pandas aggregations."
        sampleChips={SUGGESTED_QUESTIONS.slice(0, 4)}
        highlights={[
          { title: "Zero-Hallucination Grounding", detail: "Every dollar figure, growth % & top product is computed deterministically before answering." },
          { title: "Inline Recharts Visuals", detail: "Relevant answers automatically render responsive bar or trend line charts inside chat." },
          { title: "Built-In Offline Fallback", detail: "Works seamlessly with OpenAI/Gemini APIs or the zero-key rule-based engine." },
        ]}
        onLoadDemo={loadDemoDataset}
      />
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight flex items-center gap-2">
          <Bot className="w-6 h-6 text-indigo-600" /> AI Insights & Ask InsightAI
        </h1>
        <p className="text-sm text-slate-500 dark:text-slate-400">
          Grounded business intelligence calculated directly from {activeDataset.name}.
        </p>
      </div>

      {/* AI Business Insights Section */}
      {loadingInsights && !insights ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <CardSkeleton />
          <CardSkeleton />
        </div>
      ) : error ? (
        <ErrorState message={error} onRetry={loadInsights} />
      ) : insights ? (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <div className="lg:col-span-7 space-y-4">
            <div className="rounded-2xl border border-indigo-200 dark:border-indigo-900/50 bg-indigo-50/50 dark:bg-indigo-950/20 p-5">
              <div className="flex items-center justify-between mb-2">
                <span className="text-xs font-semibold uppercase tracking-wider text-indigo-600 dark:text-indigo-400 flex items-center gap-1.5">
                  <Sparkles className="w-3.5 h-3.5" /> Executive Summary
                </span>
                <span className="text-[11px] text-slate-500">{insights.provider}</span>
              </div>
              <p className="text-sm text-slate-800 dark:text-slate-200 leading-relaxed">{insights.executive_summary}</p>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
              {insights.insights.map((item, idx) => (
                <div key={idx} className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-4 shadow-card">
                  <span className="text-[11px] font-semibold uppercase text-indigo-600 dark:text-indigo-400">{item.category}</span>
                  <h4 className="text-sm font-bold mt-1 mb-1">{item.title}</h4>
                  <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">{item.detail}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="lg:col-span-5 rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 p-5 shadow-card h-fit">
            <h3 className="text-base font-semibold flex items-center gap-2 mb-3">
              <Lightbulb className="w-4 h-4 text-amber-500" /> Recommended Actions
            </h3>
            <ul className="space-y-3">
              {insights.recommendations.map((rec, i) => (
                <li key={i} className="flex items-start gap-2.5 text-sm text-slate-700 dark:text-slate-300">
                  <span className="w-5 h-5 rounded-full bg-indigo-50 dark:bg-indigo-950 text-indigo-600 dark:text-indigo-400 text-xs font-bold flex items-center justify-center shrink-0 mt-0.5">
                    {i + 1}
                  </span>
                  <span>{rec}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      ) : null}

      {/* Ask InsightAI Conversational Assistant */}
      <div className="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-navy-900 shadow-card overflow-hidden">
        <div className="px-5 py-4 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between">
          <div>
            <h3 className="text-base font-semibold">Ask InsightAI Assistant</h3>
            <p className="text-xs text-slate-500">Safe analytics-query engine — zero arbitrary code execution, verified numbers only.</p>
          </div>
        </div>

        <div className="p-5 space-y-4 max-h-[460px] overflow-y-auto">
          {messages.length === 0 && (
            <div className="space-y-3">
              <p className="text-xs font-medium text-slate-500">Try asking a question about {activeDataset.name}:</p>
              <div className="flex flex-wrap gap-2">
                {SUGGESTED_QUESTIONS.map((q) => (
                  <button
                    key={q}
                    onClick={() => askQuestion(q)}
                    className="rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-navy-800 hover:border-indigo-400 px-3 py-1.5 text-xs font-medium text-slate-700 dark:text-slate-200 transition-colors"
                  >
                    {q}
                  </button>
                ))}
              </div>
            </div>
          )}

          {messages.map((msg, idx) => (
            <div key={idx} className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}>
              <div
                className={`max-w-2xl rounded-2xl px-4 py-3 text-sm ${
                  msg.role === "user"
                    ? "bg-indigo-600 text-white"
                    : "bg-slate-100 dark:bg-navy-800 text-slate-800 dark:text-slate-100"
                }`}
              >
                <p className="whitespace-pre-wrap leading-relaxed">{msg.text.replace(/\*\*/g, "")}</p>
                {msg.chart && (
                  <div className="mt-4 bg-white dark:bg-navy-900 rounded-xl p-3 border border-slate-200 dark:border-slate-700">
                    {msg.chart.title && <p className="text-xs font-semibold mb-2 text-slate-700 dark:text-slate-300">{msg.chart.title}</p>}
                    <div className="h-48 w-full min-w-[280px]">
                      <ResponsiveContainer width="100%" height="100%">
                        {msg.chart.type === "line" ? (
                          <LineChart data={msg.chart.data}>
                            <CartesianGrid strokeDasharray="3 3" opacity={0.3} />
                            <XAxis dataKey="date" tick={{ fontSize: 10 }} />
                            <YAxis tick={{ fontSize: 10 }} />
                            <Tooltip />
                            <Line type="monotone" dataKey={msg.chart.data[0]?.revenue !== undefined ? "revenue" : "value"} stroke="#4F46E5" strokeWidth={2} dot={false} />
                          </LineChart>
                        ) : (
                          <BarChart data={msg.chart.data}>
                            <CartesianGrid strokeDasharray="3 3" opacity={0.3} />
                            <XAxis dataKey="name" tick={{ fontSize: 10 }} />
                            <YAxis tick={{ fontSize: 10 }} />
                            <Tooltip />
                            <Bar dataKey="revenue" fill="#4F46E5" radius={[4, 4, 0, 0]} />
                          </BarChart>
                        )}
                      </ResponsiveContainer>
                    </div>
                  </div>
                )}
              </div>
            </div>
          ))}
          {asking && (
            <div className="text-xs text-slate-400 animate-pulse">Ask InsightAI is analyzing your dataset...</div>
          )}
        </div>

        <form
          onSubmit={(e) => {
            e.preventDefault();
            askQuestion(input);
          }}
          className="p-4 border-t border-slate-200 dark:border-slate-800 flex items-center gap-2.5"
        >
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask a question about revenue, products, forecasts, or risks..."
            className="flex-1 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-navy-800 px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
          <button
            type="submit"
            disabled={asking || !input.trim()}
            className="inline-flex items-center gap-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2.5 text-sm font-semibold disabled:opacity-50"
          >
            <Send className="w-4 h-4" /> Ask
          </button>
        </form>
      </div>
    </div>
  );
}

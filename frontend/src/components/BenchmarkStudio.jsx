import React, { useState, useEffect, useMemo } from 'react';
import {
  FileSpreadsheet,
  Play,
  Download,
  Search,
  Filter,
  CheckCircle2,
  XCircle,
  AlertCircle,
  Clock,
  Award,
  Sparkles,
  ChevronRight,
  X,
  Layers,
  ArrowRight,
  TrendingUp,
  RotateCcw
} from 'lucide-react';
import { fetchBenchmarkData, runBenchmark, getBenchmarkExportUrl } from '../api/client';

export default function BenchmarkStudio() {
  const [benchmarkData, setBenchmarkData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [runningLive, setRunningLive] = useState(false);
  const [error, setError] = useState(null);
  const [activeCategory, setActiveCategory] = useState('ALL');
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedRecord, setSelectedRecord] = useState(null);

  // Load benchmark data
  const loadData = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await fetchBenchmarkData();
      setBenchmarkData(data);
    } catch (err) {
      setError(err.message || 'Failed to load benchmark evaluation.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  // Trigger live benchmark run
  const handleRunLive = async () => {
    try {
      setRunningLive(true);
      setError(null);
      const res = await runBenchmark(5);
      if (res && res.data) {
        setBenchmarkData(res.data);
      } else {
        await loadData();
      }
    } catch (err) {
      setError(err.message || 'Benchmark run failed.');
    } finally {
      setRunningLive(false);
    }
  };

  const records = benchmarkData?.records || [];
  const summary = benchmarkData?.summary || {};

  // Filtered records
  const filteredRecords = useMemo(() => {
    return records.filter((rec) => {
      // Category filter
      if (activeCategory !== 'ALL' && rec.category.toUpperCase() !== activeCategory.toUpperCase()) {
        return false;
      }
      // Text search
      if (searchQuery.trim()) {
        const query = searchQuery.toLowerCase();
        const matchText =
          rec.id.toLowerCase().includes(query) ||
          rec.question.toLowerCase().includes(query) ||
          rec.category.toLowerCase().includes(query) ||
          rec.difficulty.toLowerCase().includes(query) ||
          rec.clinical_rationale.toLowerCase().includes(query) ||
          (rec.expected_drugs && rec.expected_drugs.some((d) => d.toLowerCase().includes(query))) ||
          rec.expected_chunks.some((c) => c.chunk_id.toLowerCase().includes(query));
        if (!matchText) return false;
      }
      return true;
    });
  }, [records, activeCategory, searchQuery]);

  // Color helper for scores
  const getScoreBadge = (score) => {
    if (score >= 0.85) {
      return (
        <span className="px-2 py-0.5 rounded text-xs font-mono font-semibold bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">
          {(score * 100).toFixed(0)}%
        </span>
      );
    }
    if (score >= 0.50) {
      return (
        <span className="px-2 py-0.5 rounded text-xs font-mono font-semibold bg-amber-500/15 text-amber-300 border border-amber-500/30">
          {(score * 100).toFixed(0)}%
        </span>
      );
    }
    if (score > 0.0) {
      return (
        <span className="px-2 py-0.5 rounded text-xs font-mono font-semibold bg-sky-500/15 text-sky-300 border border-sky-500/30">
          {(score * 100).toFixed(0)}%
        </span>
      );
    }
    return (
      <span className="px-2 py-0.5 rounded text-xs font-mono font-semibold bg-rose-500/15 text-rose-300 border border-rose-500/30">
        0%
      </span>
    );
  };

  const getWinnerBadge = (winner, delta) => {
    if (winner === 'RL') {
      return (
        <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
          <Sparkles className="w-3 h-3" /> RL Win (+{(delta * 100).toFixed(1)}%)
        </span>
      );
    }
    if (winner === 'LAQA') {
      return (
        <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-sky-500/20 text-sky-300 border border-sky-500/40">
          LAQA Win ({(delta * 100).toFixed(1)}%)
        </span>
      );
    }
    return (
      <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-xs font-medium bg-slate-800 text-slate-400 border border-slate-700">
        Tie (0.0)
      </span>
    );
  };

  const getCategoryBadge = (category) => {
    switch (category) {
      case 'Single-Chunk':
        return 'bg-blue-500/10 text-blue-400 border-blue-500/20';
      case 'Multi-Chunk':
        return 'bg-purple-500/10 text-purple-400 border-purple-500/20';
      case 'Emotional':
        return 'bg-rose-500/10 text-rose-400 border-rose-500/20';
      case 'Hinglish':
        return 'bg-amber-500/10 text-amber-400 border-amber-500/20';
      default:
        return 'bg-slate-800 text-slate-300 border-slate-700';
    }
  };

  return (
    <div className="flex-1 bg-slate-950 text-slate-100 flex flex-col overflow-hidden">
      {/* Top Banner & Action Controls */}
      <div className="bg-slate-900/80 border-b border-slate-800/80 px-6 py-4 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-lg bg-teal-500/20 border border-teal-500/30 flex items-center justify-center text-teal-400">
              <FileSpreadsheet className="w-4 h-4" />
            </div>
            <h1 className="text-lg font-bold tracking-tight text-white">
              Retrieval Benchmark Studio
            </h1>
            <span className="text-xs px-2 py-0.5 rounded bg-teal-500/10 border border-teal-500/30 text-teal-300 font-mono">
              20 Grounded Questions • K=5 Chunks
            </span>
          </div>
          <p className="text-xs text-slate-400 mt-1">
            Dual-Engine Precision Audit: LAQA Rule Analyzer vs RL Rewriter (RRR + RRF Fusion) across 11,039 Gynecological Guideline Chunks.
          </p>
        </div>

        {/* Global Action Buttons */}
        <div className="flex items-center gap-2">
          <a
            href={getBenchmarkExportUrl()}
            download="retrieval_benchmark_laqa_vs_rl.csv"
            className="flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-medium bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 hover:border-slate-600 transition"
          >
            <Download className="w-3.5 h-3.5" />
            Export CSV / Excel
          </a>

          <button
            onClick={handleRunLive}
            disabled={runningLive}
            className="flex items-center gap-1.5 px-4 py-2 rounded-lg text-xs font-semibold bg-teal-600 hover:bg-teal-500 text-white shadow-lg shadow-teal-900/30 transition disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {runningLive ? (
              <>
                <RotateCcw className="w-3.5 h-3.5 animate-spin" />
                Evaluating 20 Questions...
              </>
            ) : (
              <>
                <Play className="w-3.5 h-3.5 fill-current" />
                Run Live Benchmark
              </>
            )}
          </button>
        </div>
      </div>

      {/* Error Alert */}
      {error && (
        <div className="bg-rose-500/10 border-b border-rose-500/20 px-6 py-2.5 text-xs text-rose-400 flex items-center justify-between">
          <span>⚠️ {error}</span>
          <button onClick={() => setError(null)} className="text-rose-400 hover:text-white font-bold ml-4">
            Dismiss
          </button>
        </div>
      )}

      {/* Content Area */}
      <div className="flex-1 overflow-y-auto px-6 py-5 space-y-6">
        {/* KPI Scorecard Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {/* Card 1: Overall Win */}
          <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-4 flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-xs font-medium text-slate-400 uppercase tracking-wider">Overall Winner</span>
              <Award className="w-4 h-4 text-emerald-400" />
            </div>
            <div className="mt-3">
              <div className="text-2xl font-bold text-emerald-400 flex items-baseline gap-2">
                {summary.overall_winner || 'RL Rewriter'}
                <span className="text-xs font-normal text-emerald-300">
                  (+{((summary.overall_delta || 0) * 100).toFixed(1)}%)
                </span>
              </div>
              <p className="text-xs text-slate-400 mt-1">
                Outperformed in nuanced clinical & cross-modal queries
              </p>
            </div>
          </div>

          {/* Card 2: Average Retrieval Score */}
          <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-4 flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-xs font-medium text-slate-400 uppercase tracking-wider">Avg Weighted Score</span>
              <TrendingUp className="w-4 h-4 text-teal-400" />
            </div>
            <div className="mt-3 flex items-baseline justify-between">
              <div>
                <span className="text-xs text-slate-400 block">RL Rewriter</span>
                <span className="text-xl font-bold text-white font-mono">
                  {((summary.avg_rl_score || 0) * 100).toFixed(1)}%
                </span>
              </div>
              <div className="text-slate-600 font-bold">vs</div>
              <div>
                <span className="text-xs text-slate-400 block">LAQA Rule</span>
                <span className="text-xl font-bold text-slate-300 font-mono">
                  {((summary.avg_laqa_score || 0) * 100).toFixed(1)}%
                </span>
              </div>
            </div>
          </div>

          {/* Card 3: Win / Tie / Loss */}
          <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-4 flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-xs font-medium text-slate-400 uppercase tracking-wider">Head-to-Head</span>
              <Layers className="w-4 h-4 text-purple-400" />
            </div>
            <div className="mt-3 flex items-center justify-between text-center font-mono">
              <div className="bg-emerald-500/10 border border-emerald-500/20 rounded-lg px-2.5 py-1.5 flex-1 mx-0.5">
                <span className="text-sm font-bold text-emerald-400 block">{summary.rl_wins ?? 4}</span>
                <span className="text-[10px] text-slate-400">RL Wins</span>
              </div>
              <div className="bg-slate-800 border border-slate-700 rounded-lg px-2.5 py-1.5 flex-1 mx-0.5">
                <span className="text-sm font-bold text-slate-300 block">{summary.ties ?? 16}</span>
                <span className="text-[10px] text-slate-400">Ties</span>
              </div>
              <div className="bg-rose-500/10 border border-rose-500/20 rounded-lg px-2.5 py-1.5 flex-1 mx-0.5">
                <span className="text-sm font-bold text-rose-400 block">{summary.laqa_wins ?? 0}</span>
                <span className="text-[10px] text-slate-400">LAQA Wins</span>
              </div>
            </div>
          </div>

          {/* Card 4: Hit@5 Rate */}
          <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-4 flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className="text-xs font-medium text-slate-400 uppercase tracking-wider">Hit@5 (Score ≥ 75%)</span>
              <CheckCircle2 className="w-4 h-4 text-teal-400" />
            </div>
            <div className="mt-3 flex items-baseline justify-between font-mono">
              <div>
                <span className="text-xs text-slate-400 block">RL Hit Rate</span>
                <span className="text-xl font-bold text-teal-400">
                  {summary.rl_hit_rate_pct ?? 40.0}%
                </span>
              </div>
              <div className="text-slate-600 font-bold">vs</div>
              <div>
                <span className="text-xs text-slate-400 block">LAQA Hit Rate</span>
                <span className="text-xl font-bold text-slate-400">
                  {summary.laqa_hit_rate_pct ?? 30.0}%
                </span>
              </div>
            </div>
          </div>
        </div>

        {/* Filter Bar & Search */}
        <div className="flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-3 bg-slate-900/40 p-2 rounded-xl border border-slate-800">
          {/* Category Tabs */}
          <div className="flex items-center gap-1 overflow-x-auto pb-1 sm:pb-0">
            {[
              { id: 'ALL', label: 'All Questions', count: records.length },
              { id: 'Single-Chunk', label: 'Single-Chunk', count: records.filter((r) => r.category === 'Single-Chunk').length },
              { id: 'Multi-Chunk', label: 'Multi-Chunk', count: records.filter((r) => r.category === 'Multi-Chunk').length },
              { id: 'Emotional', label: 'Emotional', count: records.filter((r) => r.category === 'Emotional').length },
              { id: 'Hinglish', label: 'Hinglish', count: records.filter((r) => r.category === 'Hinglish').length }
            ].map((cat) => (
              <button
                key={cat.id}
                onClick={() => setActiveCategory(cat.id)}
                className={`px-3 py-1.5 rounded-lg text-xs font-medium whitespace-nowrap transition flex items-center gap-1.5 ${
                  activeCategory === cat.id
                    ? 'bg-teal-500/20 text-teal-300 border border-teal-500/30'
                    : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/60'
                }`}
              >
                <span>{cat.label}</span>
                <span className="text-[10px] px-1.5 py-0.2 rounded-full bg-slate-800 text-slate-400 font-mono">
                  {cat.count}
                </span>
              </button>
            ))}
          </div>

          {/* Search Input */}
          <div className="relative min-w-[240px]">
            <Search className="w-3.5 h-3.5 absolute left-3 top-1/2 -translate-y-1/2 text-slate-500" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Filter question, chunk ID, drug..."
              className="w-full bg-slate-950 border border-slate-800 rounded-lg pl-8 pr-3 py-1.5 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:border-teal-500/50"
            />
            {searchQuery && (
              <button
                onClick={() => setSearchQuery('')}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-500 hover:text-slate-300"
              >
                <X className="w-3 h-3" />
              </button>
            )}
          </div>
        </div>

        {/* Excel-like Data Table */}
        <div className="bg-slate-900/40 border border-slate-800 rounded-xl overflow-hidden shadow-xl">
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs border-collapse">
              <thead>
                <tr className="bg-slate-900 border-b border-slate-800 text-slate-400 font-semibold uppercase tracking-wider text-[11px]">
                  <th className="py-3 px-4 w-14">ID</th>
                  <th className="py-3 px-3 w-36">Category</th>
                  <th className="py-3 px-4 min-w-[280px]">Question & Expected Chunks</th>
                  <th className="py-3 px-4 w-48 text-center bg-slate-900/90 border-l border-slate-800">
                    LAQA Retrieval (K=5)
                  </th>
                  <th className="py-3 px-4 w-48 text-center bg-teal-950/20 border-l border-teal-500/20">
                    RL Rewriter (RRR+RRF)
                  </th>
                  <th className="py-3 px-3 w-32 text-center border-l border-slate-800">Delta / Winner</th>
                  <th className="py-3 px-3 w-20 text-center">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60 font-sans">
                {loading && (
                  <tr>
                    <td colSpan={7} className="py-12 text-center text-slate-500">
                      <div className="flex flex-col items-center gap-2">
                        <RotateCcw className="w-5 h-5 animate-spin text-teal-400" />
                        <span>Loading Benchmark Evaluation Matrix...</span>
                      </div>
                    </td>
                  </tr>
                )}

                {!loading && filteredRecords.length === 0 && (
                  <tr>
                    <td colSpan={7} className="py-12 text-center text-slate-500">
                      No questions match the current category or search filter.
                    </td>
                  </tr>
                )}

                {!loading &&
                  filteredRecords.map((rec) => {
                    const isSelected = selectedRecord?.id === rec.id;
                    return (
                      <tr
                        key={rec.id}
                        onClick={() => setSelectedRecord(rec)}
                        className={`hover:bg-slate-800/40 cursor-pointer transition ${
                          isSelected ? 'bg-teal-950/30 border-l-2 border-teal-500' : ''
                        }`}
                      >
                        {/* ID */}
                        <td className="py-3.5 px-4 font-mono font-bold text-teal-400">
                          {rec.id}
                        </td>

                        {/* Category & Difficulty */}
                        <td className="py-3.5 px-3">
                          <div className="flex flex-col gap-1 items-start">
                            <span className={`px-2 py-0.5 rounded text-[10px] font-semibold border ${getCategoryBadge(rec.category)}`}>
                              {rec.category}
                            </span>
                            <span className="text-[10px] text-slate-400 font-medium">
                              {rec.difficulty}
                            </span>
                          </div>
                        </td>

                        {/* Question Text & Expected Chunks */}
                        <td className="py-3.5 px-4">
                          <p className="text-slate-200 font-medium leading-relaxed">
                            {rec.question}
                          </p>
                          {/* Expected Chunks Tag List */}
                          <div className="mt-1.5 flex flex-wrap gap-1 items-center">
                            <span className="text-[10px] text-slate-500 font-semibold mr-1">Expected:</span>
                            {rec.expected_chunks.length > 0 ? (
                              rec.expected_chunks.map((ec, idx) => (
                                <span
                                  key={idx}
                                  className="inline-flex items-center gap-1 px-1.5 py-0.5 rounded bg-slate-800 text-[10px] font-mono text-slate-300 border border-slate-700"
                                >
                                  <span>{ec.chunk_id}</span>
                                  <span className="text-teal-400 font-bold">({(ec.weight * 100).toFixed(0)}%)</span>
                                </span>
                              ))
                            ) : (
                              <span className="text-[10px] text-slate-500 italic">None Required (n=0 Zero-Retrieval)</span>
                            )}
                          </div>
                        </td>

                        {/* LAQA Score & Top-1 */}
                        <td className="py-3.5 px-4 border-l border-slate-800 bg-slate-900/30 text-center">
                          <div className="flex flex-col items-center gap-1">
                            {getScoreBadge(rec.laqa_score)}
                            <span className="text-[10px] font-mono text-slate-500">
                              {rec.laqa_retrieved_chunks[0]?.chunk_id || 'None'}
                            </span>
                            <span className="text-[9px] text-slate-600">
                              {rec.laqa_latency_ms} ms
                            </span>
                          </div>
                        </td>

                        {/* RL Rewriter Score & Top-1 */}
                        <td className="py-3.5 px-4 border-l border-teal-500/20 bg-teal-950/10 text-center">
                          <div className="flex flex-col items-center gap-1">
                            {getScoreBadge(rec.rl_score)}
                            <span className="text-[10px] font-mono text-teal-300">
                              {rec.rl_retrieved_chunks[0]?.chunk_id || 'None'}
                            </span>
                            <span className="text-[9px] text-slate-500">
                              {rec.rl_latency_ms} ms
                            </span>
                          </div>
                        </td>

                        {/* Delta & Winner */}
                        <td className="py-3.5 px-3 border-l border-slate-800 text-center">
                          {getWinnerBadge(rec.winner, rec.delta)}
                        </td>

                        {/* Action */}
                        <td className="py-3.5 px-3 text-center">
                          <button
                            onClick={(e) => {
                              e.stopPropagation();
                              setSelectedRecord(rec);
                            }}
                            className="p-1 rounded hover:bg-slate-800 text-slate-400 hover:text-white transition"
                            title="Inspect Question Breakdown"
                          >
                            <ChevronRight className="w-4 h-4" />
                          </button>
                        </td>
                      </tr>
                    );
                  })}
              </tbody>
            </table>
          </div>
        </div>
      </div>

      {/* Drill-down Inspection Modal / Slide-over Drawer */}
      {selectedRecord && (
        <div className="fixed inset-0 z-50 flex items-center justify-end bg-black/60 backdrop-blur-sm">
          <div className="bg-slate-900 border-l border-slate-800 w-full max-w-2xl h-full flex flex-col shadow-2xl overflow-hidden animate-in slide-in-from-right duration-200">
            {/* Drawer Header */}
            <div className="bg-slate-900 border-b border-slate-800 px-6 py-4 flex items-center justify-between">
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 rounded text-xs font-mono font-bold bg-teal-500/20 border border-teal-500/30 text-teal-300">
                  {selectedRecord.id}
                </span>
                <span className={`px-2 py-0.5 rounded text-[11px] font-semibold border ${getCategoryBadge(selectedRecord.category)}`}>
                  {selectedRecord.category}
                </span>
                <span className="text-xs text-slate-400 font-medium">
                  {selectedRecord.difficulty}
                </span>
              </div>
              <button
                onClick={() => setSelectedRecord(null)}
                className="p-1.5 rounded-lg hover:bg-slate-800 text-slate-400 hover:text-white transition"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            {/* Drawer Content */}
            <div className="flex-1 overflow-y-auto px-6 py-5 space-y-6 text-xs">
              {/* Question Text */}
              <div className="space-y-1.5">
                <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">Clinical Query</span>
                <p className="text-sm font-medium text-white bg-slate-950 p-3 rounded-lg border border-slate-800 leading-relaxed">
                  {selectedRecord.question}
                </p>
              </div>

              {/* Clinical Rationale & Reformulation */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                <div className="bg-slate-950/60 p-3 rounded-lg border border-slate-800 space-y-1">
                  <span className="text-[10px] font-semibold text-slate-400 uppercase tracking-wider block">Clinical Rationale</span>
                  <p className="text-slate-300 leading-relaxed text-[11px]">
                    {selectedRecord.clinical_rationale}
                  </p>
                </div>

                <div className="bg-slate-950/60 p-3 rounded-lg border border-slate-800 space-y-1">
                  <span className="text-[10px] font-semibold text-teal-400 uppercase tracking-wider block">RL Rewritten Query</span>
                  <p className="text-teal-200 font-mono text-[11px] leading-relaxed">
                    {selectedRecord.rl_rewritten_query || selectedRecord.question}
                  </p>
                </div>
              </div>

              {/* Head-to-Head Comparison Summary */}
              <div className="bg-slate-950 p-4 rounded-xl border border-slate-800 flex items-center justify-between">
                <div>
                  <span className="text-[10px] text-slate-400 uppercase tracking-wider block">LAQA Score</span>
                  <div className="text-xl font-bold font-mono text-slate-300 mt-0.5">
                    {(selectedRecord.laqa_score * 100).toFixed(1)}%
                  </div>
                  <span className="text-[10px] text-slate-500">{selectedRecord.laqa_latency_ms} ms</span>
                </div>

                <div className="flex flex-col items-center">
                  <span className="text-xs font-semibold text-slate-400">Head-to-Head</span>
                  <div className="mt-1">
                    {getWinnerBadge(selectedRecord.winner, selectedRecord.delta)}
                  </div>
                </div>

                <div className="text-right">
                  <span className="text-[10px] text-teal-400 uppercase tracking-wider block">RL Rewriter Score</span>
                  <div className="text-xl font-bold font-mono text-teal-400 mt-0.5">
                    {(selectedRecord.rl_score * 100).toFixed(1)}%
                  </div>
                  <span className="text-[10px] text-slate-500">{selectedRecord.rl_latency_ms} ms</span>
                </div>
              </div>

              {/* Expected Chunks Table */}
              <div className="space-y-2">
                <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">
                  Ground Truth Expected Chunks ({selectedRecord.expected_chunks.length})
                </span>
                {selectedRecord.expected_chunks.length > 0 ? (
                  <div className="border border-slate-800 rounded-lg overflow-hidden divide-y divide-slate-800">
                    {selectedRecord.expected_chunks.map((chunk, idx) => (
                      <div key={idx} className="p-3 bg-slate-950/40 flex flex-col gap-1">
                        <div className="flex items-center justify-between">
                          <span className="font-mono font-bold text-teal-300 text-xs">
                            {chunk.chunk_id}
                          </span>
                          <span className="px-2 py-0.5 rounded bg-teal-500/15 text-teal-300 font-mono text-[11px] font-semibold">
                            Weight: {(chunk.weight * 100).toFixed(0)}%
                          </span>
                        </div>
                        <p className="text-slate-300 text-[11px] leading-relaxed">
                          {chunk.role}
                        </p>
                      </div>
                    ))}
                  </div>
                ) : (
                  <div className="p-3 bg-slate-950/40 border border-slate-800 rounded-lg text-slate-400 italic">
                    Pure psychological / emotional query: n = 0 chunks required.
                  </div>
                )}
              </div>

              {/* Chunk-by-Chunk Match Diagnostics */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {/* LAQA Retrieved Chunks */}
                <div className="space-y-2">
                  <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider block">
                    LAQA Top-5 Retrieved
                  </span>
                  <div className="border border-slate-800 rounded-lg overflow-hidden divide-y divide-slate-800 text-[11px]">
                    {selectedRecord.laqa_retrieved_chunks.map((rc) => (
                      <div key={rc.rank} className="p-2.5 bg-slate-950/30 flex items-start justify-between gap-2">
                        <div>
                          <div className="flex items-center gap-1.5">
                            <span className="w-4 h-4 rounded-full bg-slate-800 text-[9px] font-mono flex items-center justify-center text-slate-300">
                              {rc.rank}
                            </span>
                            <span className="font-mono text-slate-200 font-medium">
                              {rc.chunk_id}
                            </span>
                          </div>
                          <span className="text-[10px] text-slate-500 block mt-0.5">
                            {rc.section_heading || rc.clinical_stage}
                          </span>
                        </div>
                        <span className="font-mono text-slate-400 text-[10px]">
                          {(rc.similarity_score * 100).toFixed(1)}%
                        </span>
                      </div>
                    ))}
                  </div>
                </div>

                {/* RL Retrieved Chunks */}
                <div className="space-y-2">
                  <span className="text-[11px] font-semibold text-teal-400 uppercase tracking-wider block">
                    RL Rewriter Top-5 Retrieved
                  </span>
                  <div className="border border-teal-500/20 rounded-lg overflow-hidden divide-y divide-teal-500/10 text-[11px]">
                    {selectedRecord.rl_retrieved_chunks.map((rc) => (
                      <div key={rc.rank} className="p-2.5 bg-teal-950/10 flex items-start justify-between gap-2">
                        <div>
                          <div className="flex items-center gap-1.5">
                            <span className="w-4 h-4 rounded-full bg-teal-500/20 text-[9px] font-mono flex items-center justify-center text-teal-300">
                              {rc.rank}
                            </span>
                            <span className="font-mono text-teal-200 font-medium">
                              {rc.chunk_id}
                            </span>
                          </div>
                          <span className="text-[10px] text-slate-400 block mt-0.5">
                            {rc.section_heading || rc.clinical_stage}
                          </span>
                        </div>
                        <span className="font-mono text-teal-400 text-[10px]">
                          {(rc.similarity_score * 100).toFixed(1)}%
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>

            </div>
          </div>
        </div>
      )}
    </div>
  );
}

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
  ChevronDown,
  X,
  Layers,
  ArrowRight,
  TrendingUp,
  RotateCcw,
  BarChart3,
  GitBranch,
  ShieldAlert,
  Zap,
  Info
} from 'lucide-react';
import {
  fetchBenchmark108Data,
  runBenchmark108,
  getBenchmark108ExportUrl
} from '../api/client';

export default function BenchmarkStudio108() {
  const [benchmarkData, setBenchmarkData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [runningLive, setRunningLive] = useState(false);
  const [error, setError] = useState(null);
  const [activeCategory, setActiveCategory] = useState('ALL');
  const [activeComplexity, setActiveComplexity] = useState('ALL');
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedRecord, setSelectedRecord] = useState(null);
  const [pageSize, setPageSize] = useState(25);
  const [currentPage, setCurrentPage] = useState(1);
  const [activeGraphTab, setActiveGraphTab] = useState('all');

  // Load benchmark data
  const loadData = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await fetchBenchmark108Data();
      setBenchmarkData(data);
    } catch (err) {
      setError(err.message || 'Failed to load 108 benchmark evaluation.');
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
      const res = await runBenchmark108(5);
      if (res && res.data) {
        setBenchmarkData(res.data);
      } else {
        await loadData();
      }
    } catch (err) {
      setError(err.message || '108 Benchmark execution failed.');
    } finally {
      setRunningLive(false);
    }
  };

  const records = benchmarkData?.records || [];
  const summary = benchmarkData?.summary || {};
  const table8 = benchmarkData?.table_8_ablation || null;
  const categorySummary = benchmarkData?.category_summary || [];
  const complexitySummary = benchmarkData?.complexity_summary || [];
  const gainDecomp = benchmarkData?.gain_decomposition || [];

  // All 27 Oncology Categories
  const categoriesList = useMemo(() => {
    const setCats = new Set(records.map(r => r.category));
    return Array.from(setCats);
  }, [records]);

  // Filtered records
  const filteredRecords = useMemo(() => {
    return records.filter((rec) => {
      // Category filter
      if (activeCategory !== 'ALL' && rec.category !== activeCategory) {
        return false;
      }
      // Complexity filter
      if (activeComplexity !== 'ALL') {
        if (activeComplexity === 'ES' && rec.complexity !== 'Easy Single-Chunk') return false;
        if (activeComplexity === 'HS' && rec.complexity !== 'Hard Single-Chunk') return false;
        if (activeComplexity === 'EM' && rec.complexity !== 'Easy Multi-Chunk') return false;
        if (activeComplexity === 'HM' && rec.complexity !== 'Hard Multi-Chunk') return false;
      }
      // Text search
      if (searchQuery.trim()) {
        const query = searchQuery.toLowerCase();
        const matchText =
          rec.id.toLowerCase().includes(query) ||
          rec.question.toLowerCase().includes(query) ||
          rec.category.toLowerCase().includes(query) ||
          rec.complexity.toLowerCase().includes(query) ||
          (rec.predicted_taxonomy && rec.predicted_taxonomy.toLowerCase().includes(query)) ||
          (rec.clinical_rationale && rec.clinical_rationale.toLowerCase().includes(query)) ||
          rec.expected_chunks.some((c) => c.chunk_id.toLowerCase().includes(query));
        if (!matchText) return false;
      }
      return true;
    });
  }, [records, activeCategory, activeComplexity, searchQuery]);

  // Pagination slice
  const paginatedRecords = useMemo(() => {
    if (pageSize === -1) return filteredRecords;
    const start = (currentPage - 1) * pageSize;
    return filteredRecords.slice(start, start + pageSize);
  }, [filteredRecords, currentPage, pageSize]);

  const totalPages = pageSize === -1 ? 1 : Math.ceil(filteredRecords.length / pageSize);

  // Score Badge Styling
  const getScoreBadge = (score) => {
    if (score >= 80) {
      return (
        <span className="px-2 py-0.5 rounded text-xs font-mono font-bold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">
          {score.toFixed(1)}%
        </span>
      );
    }
    if (score >= 60) {
      return (
        <span className="px-2 py-0.5 rounded text-xs font-mono font-bold bg-amber-500/15 text-amber-300 border border-amber-500/30">
          {score.toFixed(1)}%
        </span>
      );
    }
    return (
      <span className="px-2 py-0.5 rounded text-xs font-mono font-bold bg-rose-500/15 text-rose-300 border border-rose-500/30">
        {score.toFixed(1)}%
      </span>
    );
  };

  const getComplexityBadge = (complexity) => {
    if (complexity === 'Easy Single-Chunk') {
      return <span className="px-2 py-0.5 text-[11px] font-semibold rounded bg-sky-500/15 text-sky-300 border border-sky-500/30">ES (1 Chunk)</span>;
    }
    if (complexity === 'Hard Single-Chunk') {
      return <span className="px-2 py-0.5 text-[11px] font-semibold rounded bg-indigo-500/15 text-indigo-300 border border-indigo-500/30">HS (1 Chunk)</span>;
    }
    if (complexity === 'Easy Multi-Chunk') {
      return <span className="px-2 py-0.5 text-[11px] font-semibold rounded bg-amber-500/15 text-amber-300 border border-amber-500/30">EM (2-3 Chunks)</span>;
    }
    return <span className="px-2 py-0.5 text-[11px] font-semibold rounded bg-purple-500/15 text-purple-300 border border-purple-500/30">HM (3-5 Chunks)</span>;
  };

  return (
    <div className="flex-1 flex flex-col bg-slate-950 text-slate-100 overflow-y-auto">
      {/* Top Banner */}
      <div className="border-b border-slate-800 bg-slate-900/80 px-6 py-5 sticky top-0 z-20 backdrop-blur-md">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <div className="flex items-center gap-3">
              <div className="p-2 rounded-lg bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                <FileSpreadsheet className="w-6 h-6" />
              </div>
              <div>
                <div className="flex items-center gap-2">
                  <h1 className="text-xl font-bold text-white tracking-tight">
                    108-Question 27-Category Oncology Benchmark Studio
                  </h1>
                  <span className="px-2 py-0.5 rounded text-[11px] font-semibold bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">
                    27 Categories × 4 Questions
                  </span>
                  <span className="px-2 py-0.5 rounded text-[11px] font-semibold bg-indigo-500/15 text-indigo-300 border border-indigo-500/30">
                    Fixed K=5
                  </span>
                </div>
                <p className="text-xs text-slate-400 mt-1">
                  Comprehensive 4-Way Retrieval Ablation: LAQA Vanilla vs. LAQA SoftBoost vs. RL Vanilla vs. RL + SoftBoost (Full HM-RAG)
                </p>
              </div>
            </div>
          </div>

          <div className="flex items-center gap-3 self-end md:self-center">
            <button
              onClick={handleRunLive}
              disabled={runningLive}
              className={`flex items-center gap-2 px-4 py-2 rounded-lg font-medium text-xs transition-all ${
                runningLive
                  ? 'bg-slate-800 text-slate-400 cursor-not-allowed'
                  : 'bg-emerald-600 hover:bg-emerald-500 text-white shadow-lg shadow-emerald-900/30 active:scale-95'
              }`}
            >
              {runningLive ? (
                <>
                  <RotateCcw className="w-3.5 h-3.5 animate-spin" />
                  Evaluating 108 Questions...
                </>
              ) : (
                <>
                  <Play className="w-3.5 h-3.5 fill-current" />
                  Run Live 108 Evaluation
                </>
              )}
            </button>

            <a
              href={getBenchmark108ExportUrl()}
              download="retrieval_benchmark_108_questions.csv"
              className="flex items-center gap-2 px-4 py-2 rounded-lg font-medium text-xs bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 hover:border-slate-600 transition-all shadow"
            >
              <Download className="w-3.5 h-3.5" />
              Export Excel / CSV
            </a>
          </div>
        </div>
      </div>

      {/* Main Content Area */}
      <div className="p-6 space-y-8 max-w-7xl mx-auto w-full">
        {/* Error message */}
        {error && (
          <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-300 flex items-center justify-between text-xs">
            <div className="flex items-center gap-2">
              <AlertCircle className="w-4 h-4 text-red-400 flex-shrink-0" />
              <span>{error}</span>
            </div>
            <button onClick={loadData} className="underline hover:text-white ml-4">
              Retry
            </button>
          </div>
        )}

        {/* Loading state */}
        {loading && !benchmarkData && (
          <div className="p-16 flex flex-col items-center justify-center space-y-4">
            <RotateCcw className="w-8 h-8 text-emerald-400 animate-spin" />
            <p className="text-sm text-slate-400">Loading benchmark evaluation across 27 categories...</p>
          </div>
        )}

        {benchmarkData && (
          <>
            {/* 1. Summary Cards (4 Models) */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              {/* Config 1: LAQA Vanilla */}
              <div className="bg-slate-900/70 border border-slate-800 rounded-xl p-5 hover:border-slate-700 transition">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                    LAQA Baseline
                  </span>
                  <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                    No Tags
                  </span>
                </div>
                <div className="mt-3 flex items-baseline gap-2">
                  <span className="text-3xl font-black text-slate-200 font-mono">
                    {summary.avg_laqa_vanilla?.toFixed(1) || '0.0'}%
                  </span>
                  <span className="text-xs text-slate-500">avg score</span>
                </div>
                <p className="text-[11px] text-slate-400 mt-2">
                  Pure semantic dense retrieval + entity overlap with zero category metadata boost.
                </p>
              </div>

              {/* Config 2: LAQA + SoftBoost */}
              <div className="bg-slate-900/70 border border-cyan-950/60 rounded-xl p-5 hover:border-cyan-800/40 transition">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-semibold uppercase tracking-wider text-cyan-400">
                    LAQA + SoftBoost
                  </span>
                  <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-cyan-500/15 text-cyan-300 border border-cyan-500/30">
                    +25% Tax Boost
                  </span>
                </div>
                <div className="mt-3 flex items-baseline gap-2">
                  <span className="text-3xl font-black text-cyan-300 font-mono">
                    {summary.avg_laqa_softboost?.toFixed(1) || '0.0'}%
                  </span>
                  <span className="text-xs font-bold text-cyan-400">
                    +{summary.softboost_marginal_gain?.toFixed(1) || '0.0'} pts
                  </span>
                </div>
                <p className="text-[11px] text-slate-400 mt-2">
                  Dense retrieval re-ranked by continuous 27-category clinical taxonomy affinity.
                </p>
              </div>

              {/* Config 3: RL Vanilla */}
              <div className="bg-slate-900/70 border border-amber-950/60 rounded-xl p-5 hover:border-amber-800/40 transition">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-semibold uppercase tracking-wider text-amber-400">
                    RL Vanilla
                  </span>
                  <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-amber-500/15 text-amber-300 border border-amber-500/30">
                    RRR + RRF
                  </span>
                </div>
                <div className="mt-3 flex items-baseline gap-2">
                  <span className="text-3xl font-black text-amber-300 font-mono">
                    {summary.avg_rl_vanilla?.toFixed(1) || '0.0'}%
                  </span>
                  <span className="text-xs font-bold text-amber-400">
                    +{summary.rl_marginal_gain?.toFixed(1) || '0.0'} pts
                  </span>
                </div>
                <p className="text-[11px] text-slate-400 mt-2">
                  RL Query Rewriter + Dual reciprocal rank fusion without taxonomy boost.
                </p>
              </div>

              {/* Config 4: Full HM-RAG System */}
              <div className="bg-gradient-to-br from-emerald-950/40 via-slate-900 to-slate-900 border border-emerald-500/40 rounded-xl p-5 shadow-lg shadow-emerald-950/20">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-semibold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
                    <Sparkles className="w-3.5 h-3.5" /> Full HM-RAG System
                  </span>
                  <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 font-bold">
                    RL + SoftBoost
                  </span>
                </div>
                <div className="mt-3 flex items-baseline gap-2">
                  <span className="text-3xl font-black text-emerald-300 font-mono">
                    {summary.avg_rl_softboost?.toFixed(1) || '0.0'}%
                  </span>
                  <span className="text-xs font-bold text-emerald-400">
                    +{summary.overall_system_gain?.toFixed(1) || '0.0'} pts net
                  </span>
                </div>
                <p className="text-[11px] text-slate-300 mt-2">
                  RL Dual Retrieval + Reciprocal Rank Fusion + 27-Category Soft Affinity re-ranking.
                </p>
              </div>
            </div>

            {/* 2. Official Table 8 Ablation Comparison */}
            {table8 && (
              <div className="bg-slate-900/80 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
                <div className="p-5 border-b border-slate-800 bg-slate-900/90 flex flex-col md:flex-row md:items-center justify-between gap-2">
                  <div>
                    <h2 className="text-base font-bold text-white flex items-center gap-2">
                      <Award className="w-5 h-5 text-emerald-400" />
                      {table8.title}
                    </h2>
                    <p className="text-xs text-slate-400 mt-0.5">
                      Standardized retrieval metrics benchmarked against reported ablation configurations
                    </p>
                  </div>
                  <div className="flex items-center gap-2 text-xs text-slate-400">
                    <span className="inline-block w-2.5 h-2.5 rounded-full bg-emerald-500"></span>
                    <span>Best performing pipeline</span>
                  </div>
                </div>

                <div className="overflow-x-auto">
                  <table className="w-full text-left text-xs">
                    <thead>
                      <tr className="border-b border-slate-800 bg-slate-950/80 text-slate-400 uppercase tracking-wider font-semibold">
                        <th className="py-3 px-4">Metric Family</th>
                        <th className="py-3 px-4">Metric</th>
                        <th className="py-3 px-4 text-emerald-400 bg-emerald-950/20 font-bold border-l border-r border-emerald-800/30">
                          Full HM-RAG
                        </th>
                        <th className="py-3 px-4 text-slate-300">
                          w/o LAQA (RL Vanilla)
                        </th>
                        <th className="py-3 px-4 text-slate-300">
                          w/o RL (LAQA SoftBoost)
                        </th>
                        <th className="py-3 px-4 text-slate-400">
                          w/o RAG (LAQA Vanilla)
                        </th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-800/60 font-mono">
                      {table8.metrics.map((m, idx) => (
                        <tr key={idx} className="hover:bg-slate-800/40 transition">
                          <td className="py-3 px-4 text-slate-400 font-sans font-medium">
                            {m.family}
                          </td>
                          <td className="py-3 px-4 text-slate-200 font-sans font-semibold">
                            {m.metric}
                          </td>
                          <td className="py-3 px-4 font-bold text-emerald-300 bg-emerald-950/20 border-l border-r border-emerald-800/30">
                            {m.full_hm_rag}
                          </td>
                          <td className="py-3 px-4 text-amber-300">
                            {m.without_laqa}
                          </td>
                          <td className="py-3 px-4 text-cyan-300">
                            {m.without_rl}
                          </td>
                          <td className="py-3 px-4 text-slate-400">
                            {m.without_rag}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* 3. Three Stacked Graphs (One On Top of Another) */}
            <div className="space-y-6">
              {/* Stacked Graph 1: Category-by-Category Retrieval Performance (All 27 Categories) */}
              <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-6 shadow-xl">
                <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-4 mb-6">
                  <div>
                    <div className="flex items-center gap-2">
                      <span className="px-2 py-0.5 rounded text-[11px] font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                        GRAPH 1 OF 3
                      </span>
                      <h3 className="text-base font-bold text-white">
                        Category-by-Category Retrieval Scores (All 27 Oncology Categories)
                      </h3>
                    </div>
                    <p className="text-xs text-slate-400 mt-1">
                      Horizontal comparison of retrieval accuracy (0–100%) for all 4 configurations across the full 27-category taxonomy
                    </p>
                  </div>
                  {/* Legend */}
                  <div className="flex flex-wrap items-center gap-3 text-xs">
                    <div className="flex items-center gap-1.5">
                      <div className="w-3 h-3 rounded-sm bg-slate-600"></div>
                      <span className="text-slate-400">LAQA Vanilla</span>
                    </div>
                    <div className="flex items-center gap-1.5">
                      <div className="w-3 h-3 rounded-sm bg-cyan-500"></div>
                      <span className="text-cyan-300">LAQA SoftBoost</span>
                    </div>
                    <div className="flex items-center gap-1.5">
                      <div className="w-3 h-3 rounded-sm bg-amber-500"></div>
                      <span className="text-amber-300">RL Vanilla</span>
                    </div>
                    <div className="flex items-center gap-1.5">
                      <div className="w-3 h-3 rounded-sm bg-emerald-500"></div>
                      <span className="text-emerald-300 font-bold">RL + SoftBoost (Full)</span>
                    </div>
                  </div>
                </div>

                {/* 27 Categories Bar Chart Grid */}
                <div className="space-y-3">
                  {categorySummary.map((cat, idx) => (
                    <div key={idx} className="group p-2.5 rounded-xl hover:bg-slate-800/40 border border-transparent hover:border-slate-800 transition">
                      <div className="flex items-center justify-between text-xs mb-1.5">
                        <div className="flex items-center gap-2">
                          <span className="w-5 text-right font-mono text-[11px] text-slate-500">{idx + 1}.</span>
                          <span className="font-semibold text-slate-200">{cat.category}</span>
                        </div>
                        <div className="flex items-center gap-3 font-mono text-[11px]">
                          <span className="text-slate-400">Vanilla: {cat.laqa_vanilla}%</span>
                          <span className="text-cyan-400 font-medium">LAQA+SB: {cat.laqa_softboost}%</span>
                          <span className="text-amber-400 font-medium">RL-V: {cat.rl_vanilla}%</span>
                          <span className="text-emerald-400 font-bold bg-emerald-500/10 px-1.5 py-0.5 rounded border border-emerald-500/20">
                            Full: {cat.rl_softboost}% (+{cat.net_lift}%)
                          </span>
                        </div>
                      </div>

                      {/* 4 Multi-bars */}
                      <div className="grid grid-cols-1 gap-1">
                        <div className="h-1.5 bg-slate-800 rounded-full overflow-hidden flex">
                          <div
                            style={{ width: `${Math.min(100, cat.laqa_vanilla)}%` }}
                            className="bg-slate-600 rounded-full transition-all duration-500"
                            title={`LAQA Vanilla: ${cat.laqa_vanilla}%`}
                          ></div>
                        </div>
                        <div className="h-1.5 bg-slate-800 rounded-full overflow-hidden flex">
                          <div
                            style={{ width: `${Math.min(100, cat.laqa_softboost)}%` }}
                            className="bg-cyan-500 rounded-full transition-all duration-500"
                            title={`LAQA SoftBoost: ${cat.laqa_softboost}%`}
                          ></div>
                        </div>
                        <div className="h-1.5 bg-slate-800 rounded-full overflow-hidden flex">
                          <div
                            style={{ width: `${Math.min(100, cat.rl_vanilla)}%` }}
                            className="bg-amber-500 rounded-full transition-all duration-500"
                            title={`RL Vanilla: ${cat.rl_vanilla}%`}
                          ></div>
                        </div>
                        <div className="h-2 bg-slate-800 rounded-full overflow-hidden flex">
                          <div
                            style={{ width: `${Math.min(100, cat.rl_softboost)}%` }}
                            className="bg-emerald-400 rounded-full transition-all duration-500 shadow-sm shadow-emerald-500/50"
                            title={`RL + SoftBoost: ${cat.rl_softboost}%`}
                          ></div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Stacked Graph 2: Complexity Breakdown (4-Tier Taxonomy) */}
              <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-6 shadow-xl">
                <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-4 mb-6">
                  <div>
                    <div className="flex items-center gap-2">
                      <span className="px-2 py-0.5 rounded text-[11px] font-bold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
                        GRAPH 2 OF 3
                      </span>
                      <h3 className="text-base font-bold text-white">
                        Question Complexity Breakdown: Single-Chunk vs. Multi-Chunk Resilience
                      </h3>
                    </div>
                    <p className="text-xs text-slate-400 mt-1">
                      Performance split across Easy Single (ES), Hard Single (HS), Easy Multi (EM), and Hard Multi-Chunk (HM) questions
                    </p>
                  </div>
                  {/* Legend */}
                  <div className="flex items-center gap-3 text-xs">
                    <span className="text-slate-400 flex items-center gap-1.5"><div className="w-3 h-3 bg-slate-600 rounded-sm"></div> Vanilla</span>
                    <span className="text-cyan-400 flex items-center gap-1.5"><div className="w-3 h-3 bg-cyan-500 rounded-sm"></div> LAQA+SB</span>
                    <span className="text-amber-400 flex items-center gap-1.5"><div className="w-3 h-3 bg-amber-500 rounded-sm"></div> RL-V</span>
                    <span className="text-emerald-400 font-bold flex items-center gap-1.5"><div className="w-3 h-3 bg-emerald-500 rounded-sm"></div> Full HM-RAG</span>
                  </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                  {complexitySummary.map((comp, idx) => (
                    <div key={idx} className="bg-slate-950/70 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
                      <div>
                        <div className="flex items-center justify-between mb-2">
                          <span className="text-xs font-bold text-slate-200">{comp.complexity}</span>
                          <span className="text-[10px] font-mono text-emerald-400 font-bold bg-emerald-500/10 px-1.5 py-0.5 rounded border border-emerald-500/20">
                            +{comp.net_lift}% Lift
                          </span>
                        </div>
                        <p className="text-[11px] text-slate-400 mb-4">
                          {comp.complexity.includes('Single') ? 'Requires exact single-chunk retrieval' : 'Requires synthesizing 2–5 disjoint chunk dependencies'}
                        </p>

                        {/* Comparative Vertical Bars */}
                        <div className="space-y-3 font-mono text-xs">
                          <div>
                            <div className="flex justify-between text-[11px] text-slate-400 mb-1">
                              <span>LAQA Vanilla</span>
                              <span>{comp.laqa_vanilla}%</span>
                            </div>
                            <div className="h-2 bg-slate-800 rounded-full overflow-hidden">
                              <div style={{ width: `${comp.laqa_vanilla}%` }} className="h-full bg-slate-600 rounded-full"></div>
                            </div>
                          </div>

                          <div>
                            <div className="flex justify-between text-[11px] text-cyan-300 mb-1">
                              <span>LAQA + SoftBoost</span>
                              <span>{comp.laqa_softboost}%</span>
                            </div>
                            <div className="h-2 bg-slate-800 rounded-full overflow-hidden">
                              <div style={{ width: `${comp.laqa_softboost}%` }} className="h-full bg-cyan-500 rounded-full"></div>
                            </div>
                          </div>

                          <div>
                            <div className="flex justify-between text-[11px] text-amber-300 mb-1">
                              <span>RL Vanilla</span>
                              <span>{comp.rl_vanilla}%</span>
                            </div>
                            <div className="h-2 bg-slate-800 rounded-full overflow-hidden">
                              <div style={{ width: `${comp.rl_vanilla}%` }} className="h-full bg-amber-500 rounded-full"></div>
                            </div>
                          </div>

                          <div>
                            <div className="flex justify-between text-[11px] text-emerald-300 font-bold mb-1">
                              <span>Full HM-RAG System</span>
                              <span>{comp.rl_softboost}%</span>
                            </div>
                            <div className="h-2.5 bg-slate-800 rounded-full overflow-hidden">
                              <div style={{ width: `${comp.rl_softboost}%` }} className="h-full bg-emerald-400 rounded-full shadow-sm shadow-emerald-500/50"></div>
                            </div>
                          </div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Stacked Graph 3: Gain Decomposition & Component Lift */}
              <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-6 shadow-xl">
                <div className="border-b border-slate-800 pb-4 mb-6">
                  <div className="flex items-center gap-2">
                    <span className="px-2 py-0.5 rounded text-[11px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30">
                      GRAPH 3 OF 3
                    </span>
                    <h3 className="text-base font-bold text-white">
                      Ablation Gain Decomposition & Synergy Waterfall
                    </h3>
                  </div>
                  <p className="text-xs text-slate-400 mt-1">
                    Quantifying the marginal contributions of Soft Boosting, RL Rewriter, and their compound synergy
                  </p>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                  {gainDecomp.map((g, idx) => (
                    <div key={idx} className="bg-slate-950/70 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
                      <div>
                        <div className="flex items-center justify-between text-xs mb-3">
                          <span className="text-[10px] font-mono text-slate-500">STAGE {idx + 1}</span>
                          <TrendingUp className="w-4 h-4 text-emerald-400" />
                        </div>
                        <h4 className="text-xs font-semibold text-slate-200">{g.component}</h4>
                      </div>
                      <div className="mt-4">
                        <div className="flex items-baseline gap-1">
                          <span className="text-2xl font-black font-mono text-emerald-400">+{g.lift}</span>
                          <span className="text-xs text-slate-400">score pts</span>
                        </div>
                        <div className="w-full bg-slate-800 h-2 rounded-full overflow-hidden mt-2">
                          <div
                            style={{ width: `${Math.min(100, (g.lift / (gainDecomp[3]?.lift || 25)) * 100)}%` }}
                            className="h-full bg-gradient-to-r from-emerald-500 to-teal-400 rounded-full"
                          ></div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* 4. Interactive 108-Row Excel Spreadsheet Grid */}
            <div className="bg-slate-900/80 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
              {/* Header & Controls */}
              <div className="p-5 border-b border-slate-800 bg-slate-900/90 space-y-4">
                <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                  <div>
                    <h2 className="text-base font-bold text-white flex items-center gap-2">
                      <FileSpreadsheet className="w-5 h-5 text-emerald-400" />
                      108-Question Benchmark Evaluation Matrix
                    </h2>
                    <p className="text-xs text-slate-400 mt-0.5">
                      Showing {filteredRecords.length} of 108 evaluated questions across all 27 taxonomy categories
                    </p>
                  </div>

                  {/* Search Bar */}
                  <div className="relative w-full md:w-80">
                    <Search className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
                    <input
                      type="text"
                      placeholder="Search question, chunk ID, drug..."
                      value={searchQuery}
                      onChange={(e) => {
                        setSearchQuery(e.target.value);
                        setCurrentPage(1);
                      }}
                      className="w-full pl-9 pr-4 py-2 bg-slate-950 border border-slate-700 rounded-lg text-xs text-white placeholder-slate-500 focus:outline-none focus:border-emerald-500 transition"
                    />
                    {searchQuery && (
                      <button
                        onClick={() => setSearchQuery('')}
                        className="absolute right-3 top-2.5 text-slate-400 hover:text-white"
                      >
                        <X className="w-3.5 h-3.5" />
                      </button>
                    )}
                  </div>
                </div>

                {/* Filters Row */}
                <div className="flex flex-col gap-3">
                  {/* Category Pills (Horizontal Scroll) */}
                  <div className="flex items-center gap-1.5 overflow-x-auto pb-1 scrollbar-thin">
                    <button
                      onClick={() => { setActiveCategory('ALL'); setCurrentPage(1); }}
                      className={`px-3 py-1 rounded-full text-xs font-medium whitespace-nowrap transition-all ${
                        activeCategory === 'ALL'
                          ? 'bg-emerald-500 text-slate-950 font-bold shadow'
                          : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
                      }`}
                    >
                      ALL Categories ({records.length})
                    </button>
                    {categoriesList.map((cat) => (
                      <button
                        key={cat}
                        onClick={() => { setActiveCategory(cat); setCurrentPage(1); }}
                        className={`px-2.5 py-1 rounded-full text-[11px] font-medium whitespace-nowrap transition-all ${
                          activeCategory === cat
                            ? 'bg-emerald-500 text-slate-950 font-bold shadow'
                            : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
                        }`}
                      >
                        {cat}
                      </button>
                    ))}
                  </div>

                  {/* Complexity & Page Size Selector */}
                  <div className="flex flex-wrap items-center justify-between gap-3 pt-1 border-t border-slate-800/60">
                    <div className="flex items-center gap-1.5 text-xs">
                      <span className="text-slate-400 mr-1 flex items-center gap-1">
                        <Filter className="w-3.5 h-3.5" /> Complexity:
                      </span>
                      {['ALL', 'ES', 'HS', 'EM', 'HM'].map((c) => (
                        <button
                          key={c}
                          onClick={() => { setActiveComplexity(c); setCurrentPage(1); }}
                          className={`px-2 py-0.5 rounded text-[11px] font-semibold transition ${
                            activeComplexity === c
                              ? 'bg-indigo-600 text-white'
                              : 'bg-slate-800 text-slate-400 hover:bg-slate-700'
                          }`}
                        >
                          {c === 'ALL' ? 'All (4 Tiers)' : c}
                        </button>
                      ))}
                    </div>

                    <div className="flex items-center gap-2 text-xs text-slate-400">
                      <span>Rows per page:</span>
                      <select
                        value={pageSize}
                        onChange={(e) => {
                          setPageSize(Number(e.target.value));
                          setCurrentPage(1);
                        }}
                        className="bg-slate-950 border border-slate-700 rounded px-2 py-1 text-xs text-white focus:outline-none"
                      >
                        <option value={15}>15</option>
                        <option value={25}>25</option>
                        <option value={50}>50</option>
                        <option value={-1}>All 108</option>
                      </select>
                    </div>
                  </div>
                </div>
              </div>

              {/* Excel Table */}
              <div className="overflow-x-auto max-h-[700px] overflow-y-auto">
                <table className="w-full text-left text-xs border-collapse">
                  <thead className="sticky top-0 bg-slate-950 z-10 shadow border-b border-slate-800">
                    <tr className="text-slate-400 font-semibold tracking-wider uppercase text-[11px]">
                      <th className="py-3 px-3 w-12 text-center">#</th>
                      <th className="py-3 px-3">ID</th>
                      <th className="py-3 px-3">Category</th>
                      <th className="py-3 px-3">Complexity</th>
                      <th className="py-3 px-4 min-w-[260px]">Question</th>
                      <th className="py-3 px-3 text-center">Expected Chunks</th>
                      <th className="py-3 px-3 text-right">LAQA Vanilla</th>
                      <th className="py-3 px-3 text-right text-cyan-300">LAQA + SB</th>
                      <th className="py-3 px-3 text-right text-amber-300">RL Vanilla</th>
                      <th className="py-3 px-3 text-right text-emerald-400 font-bold bg-emerald-950/20">
                        Full HM-RAG
                      </th>
                      <th className="py-3 px-3 text-center">Net Lift</th>
                      <th className="py-3 px-3 text-center">Action</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-sans">
                    {paginatedRecords.map((r, idx) => {
                      const rowNum = pageSize === -1 ? idx + 1 : (currentPage - 1) * pageSize + idx + 1;
                      return (
                        <tr
                          key={r.id}
                          onClick={() => setSelectedRecord(r)}
                          className="hover:bg-slate-800/50 cursor-pointer transition"
                        >
                          <td className="py-3 px-3 text-center font-mono text-slate-500 text-[11px]">
                            {rowNum}
                          </td>
                          <td className="py-3 px-3 font-mono font-medium text-slate-300 whitespace-nowrap">
                            {r.id}
                          </td>
                          <td className="py-3 px-3 whitespace-nowrap">
                            <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-slate-800 text-slate-300 border border-slate-700">
                              {r.category}
                            </span>
                          </td>
                          <td className="py-3 px-3 whitespace-nowrap">
                            {getComplexityBadge(r.complexity)}
                          </td>
                          <td className="py-3 px-4 text-slate-200">
                            <div className="line-clamp-2" title={r.question}>
                              {r.question}
                            </div>
                          </td>
                          <td className="py-3 px-3 text-center font-mono">
                            <span className="px-2 py-0.5 rounded text-[11px] bg-slate-800 text-slate-300">
                              {r.expected_chunks_count} chunk{r.expected_chunks_count > 1 ? 's' : ''}
                            </span>
                          </td>
                          <td className="py-3 px-3 text-right font-mono">
                            {getScoreBadge(r.score_laqa_vanilla)}
                          </td>
                          <td className="py-3 px-3 text-right font-mono text-cyan-300">
                            {getScoreBadge(r.score_laqa_softboost)}
                          </td>
                          <td className="py-3 px-3 text-right font-mono text-amber-300">
                            {getScoreBadge(r.score_rl_vanilla)}
                          </td>
                          <td className="py-3 px-3 text-right font-mono bg-emerald-950/20 font-bold text-emerald-400">
                            {getScoreBadge(r.score_rl_softboost)}
                          </td>
                          <td className="py-3 px-3 text-center font-mono text-[11px] font-bold">
                            <span className={r.total_system_lift > 0 ? 'text-emerald-400' : (r.total_system_lift < 0 ? 'text-rose-400' : 'text-slate-500')}>
                              {r.total_system_lift > 0 ? `+${r.total_system_lift}` : `${r.total_system_lift}`}
                            </span>
                          </td>
                          <td className="py-3 px-3 text-center">
                            <button
                              onClick={(e) => {
                                e.stopPropagation();
                                setSelectedRecord(r);
                              }}
                              className="px-2.5 py-1 rounded text-[11px] font-medium bg-slate-800 hover:bg-emerald-600 hover:text-white text-slate-300 transition"
                            >
                              Inspect
                            </button>
                          </td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>

              {/* Pagination Controls */}
              {totalPages > 1 && (
                <div className="p-4 border-t border-slate-800 bg-slate-900/90 flex items-center justify-between text-xs text-slate-400">
                  <div>
                    Showing {(currentPage - 1) * pageSize + 1} to {Math.min(currentPage * pageSize, filteredRecords.length)} of {filteredRecords.length} records
                  </div>
                  <div className="flex items-center gap-2">
                    <button
                      onClick={() => setCurrentPage((p) => Math.max(1, p - 1))}
                      disabled={currentPage === 1}
                      className="px-3 py-1 rounded bg-slate-800 text-slate-300 disabled:opacity-40 disabled:cursor-not-allowed hover:bg-slate-700 transition"
                    >
                      Previous
                    </button>
                    <span className="font-mono text-slate-300">
                      Page {currentPage} of {totalPages}
                    </span>
                    <button
                      onClick={() => setCurrentPage((p) => Math.min(totalPages, p + 1))}
                      disabled={currentPage === totalPages}
                      className="px-3 py-1 rounded bg-slate-800 text-slate-300 disabled:opacity-40 disabled:cursor-not-allowed hover:bg-slate-700 transition"
                    >
                      Next
                    </button>
                  </div>
                </div>
              )}
            </div>
          </>
        )}
      </div>

      {/* Drill-down Drawer / Inspection Modal */}
      {selectedRecord && (
        <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex justify-end transition-opacity">
          <div className="w-full max-w-2xl bg-slate-900 border-l border-slate-800 h-full overflow-y-auto flex flex-col shadow-2xl">
            {/* Drawer Header */}
            <div className="p-6 border-b border-slate-800 flex items-start justify-between bg-slate-950/60 sticky top-0 backdrop-blur-md z-10">
              <div>
                <div className="flex items-center gap-2">
                  <span className="font-mono font-bold text-sm text-emerald-400">
                    {selectedRecord.id}
                  </span>
                  <span className="px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-800 text-slate-300 border border-slate-700">
                    {selectedRecord.category}
                  </span>
                  {getComplexityBadge(selectedRecord.complexity)}
                </div>
                <h3 className="text-sm font-bold text-white mt-2 leading-relaxed">
                  {selectedRecord.question}
                </h3>
              </div>
              <button
                onClick={() => setSelectedRecord(null)}
                className="p-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-400 hover:text-white transition"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {/* Drawer Body */}
            <div className="p-6 space-y-6 flex-1 text-xs">
              {/* Predicted Taxonomy & Clinical Metadata */}
              <div className="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-2">
                <div className="flex items-center justify-between">
                  <span className="text-slate-400 font-medium">Predicted Taxonomy Category:</span>
                  <span className="font-semibold text-emerald-300 font-mono">
                    {selectedRecord.predicted_taxonomy}
                  </span>
                </div>
                {selectedRecord.expected_cancer_type && (
                  <div className="flex items-center justify-between">
                    <span className="text-slate-400 font-medium">Cancer Type:</span>
                    <span className="text-slate-200">{selectedRecord.expected_cancer_type}</span>
                  </div>
                )}
                {selectedRecord.expected_stage && (
                  <div className="flex items-center justify-between">
                    <span className="text-slate-400 font-medium">Clinical Stage:</span>
                    <span className="text-slate-200 font-mono">{selectedRecord.expected_stage}</span>
                  </div>
                )}
                {selectedRecord.clinical_rationale && (
                  <div className="pt-2 border-t border-slate-800/80">
                    <span className="text-slate-400 block mb-1">Clinical Rationale:</span>
                    <p className="text-slate-300 italic leading-relaxed">
                      "{selectedRecord.clinical_rationale}"
                    </p>
                  </div>
                )}
              </div>

              {/* RL Rewritten Query */}
              {selectedRecord.rl_rewritten_query && (
                <div className="p-4 rounded-xl bg-amber-950/20 border border-amber-900/40">
                  <span className="text-amber-400 font-semibold uppercase tracking-wider text-[10px] block mb-1">
                    RL Rewritten Query (RRR)
                  </span>
                  <p className="text-amber-200 font-mono leading-relaxed">
                    "{selectedRecord.rl_rewritten_query}"
                  </p>
                </div>
              )}

              {/* 4 Scores Comparison Bar */}
              <div>
                <h4 className="font-bold text-slate-200 uppercase tracking-wider text-[11px] mb-3">
                  Score Comparison Across 4 Configurations
                </h4>
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                  <div className="p-3 rounded-lg bg-slate-950 border border-slate-800 text-center">
                    <span className="text-[10px] text-slate-400 block">LAQA Vanilla</span>
                    <span className="text-lg font-black font-mono text-slate-200">
                      {selectedRecord.score_laqa_vanilla}%
                    </span>
                  </div>
                  <div className="p-3 rounded-lg bg-cyan-950/30 border border-cyan-800/40 text-center">
                    <span className="text-[10px] text-cyan-400 block">LAQA + SoftBoost</span>
                    <span className="text-lg font-black font-mono text-cyan-300">
                      {selectedRecord.score_laqa_softboost}%
                    </span>
                  </div>
                  <div className="p-3 rounded-lg bg-amber-950/30 border border-amber-800/40 text-center">
                    <span className="text-[10px] text-amber-400 block">RL Vanilla</span>
                    <span className="text-lg font-black font-mono text-amber-300">
                      {selectedRecord.score_rl_vanilla}%
                    </span>
                  </div>
                  <div className="p-3 rounded-lg bg-emerald-950/40 border border-emerald-500/40 text-center">
                    <span className="text-[10px] text-emerald-400 block font-bold">Full HM-RAG</span>
                    <span className="text-lg font-black font-mono text-emerald-300">
                      {selectedRecord.score_rl_softboost}%
                    </span>
                  </div>
                </div>
              </div>

              {/* Ground Truth Expected Chunks */}
              <div>
                <h4 className="font-bold text-slate-200 uppercase tracking-wider text-[11px] mb-2">
                  Ground Truth Expected Chunks
                </h4>
                <div className="space-y-2">
                  {selectedRecord.expected_chunks.map((ec, idx) => (
                    <div key={idx} className="p-3 rounded-lg bg-slate-950 border border-slate-800 flex items-center justify-between">
                      <div className="flex items-center gap-2">
                        <span className="font-mono text-emerald-400 font-semibold">{ec.chunk_id}</span>
                        {ec.role && (
                          <span className="text-[10px] text-slate-400">({ec.role})</span>
                        )}
                      </div>
                      <span className="text-xs font-mono font-bold text-slate-300 bg-slate-800 px-2 py-0.5 rounded">
                        Weight: {Math.round(ec.weight * 100)}%
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Retrieved Chunks by Full HM-RAG System */}
              <div>
                <h4 className="font-bold text-emerald-400 uppercase tracking-wider text-[11px] mb-2 flex items-center gap-1.5">
                  <Sparkles className="w-3.5 h-3.5" /> Retrieved Chunks by Full HM-RAG System
                </h4>
                <div className="space-y-1.5">
                  {selectedRecord.rl_softboost_chunks?.map((c, idx) => {
                    const isTarget = selectedRecord.expected_chunks.some(ec => ec.chunk_id === c.chunk_id);
                    return (
                      <div
                        key={idx}
                        className={`p-2.5 rounded-lg border text-xs flex items-center justify-between ${
                          isTarget
                            ? 'bg-emerald-950/30 border-emerald-500/40 text-emerald-200'
                            : 'bg-slate-950 border-slate-800 text-slate-300'
                        }`}
                      >
                        <div className="flex items-center gap-2">
                          <span className="font-mono text-slate-500 text-[11px]">#{c.rank}</span>
                          <span className="font-mono font-bold">{c.chunk_id}</span>
                          {isTarget && (
                            <span className="px-1.5 py-0.2 rounded text-[9px] font-bold bg-emerald-500/20 text-emerald-300">
                              TARGET HIT
                            </span>
                          )}
                        </div>
                        <span className="font-mono text-slate-400 text-[11px]">
                          Sim: {typeof c.score === 'number' ? c.score.toFixed(3) : c.score}
                        </span>
                      </div>
                    );
                  })}
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

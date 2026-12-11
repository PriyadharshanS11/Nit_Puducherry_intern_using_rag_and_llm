import React, { useState, useEffect, useMemo } from 'react';
import {
  FileSpreadsheet,
  Play,
  Download,
  Search,
  Filter,
  CheckCircle2,
  AlertCircle,
  Award,
  Sparkles,
  ChevronRight,
  X,
  RotateCcw,
  Layers,
  ArrowRight,
  TrendingDown,
  TrendingUp,
  Tag,
  AlertTriangle
} from 'lucide-react';
import {
  fetchBenchmark200Data,
  runBenchmark200,
  getBenchmark200ExportUrl
} from '../api/client';

export default function BenchmarkStudio200() {
  const [benchmarkData, setBenchmarkData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [runningLive, setRunningLive] = useState(false);
  const [error, setError] = useState(null);
  const [activeCategory, setActiveCategory] = useState('ALL');
  const [activeComplexity, setActiveComplexity] = useState('ALL');
  const [showBlendedOnly, setShowBlendedOnly] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedRecord, setSelectedRecord] = useState(null);
  const [pageSize, setPageSize] = useState(25);
  const [currentPage, setCurrentPage] = useState(1);

  // Load benchmark data
  const loadData = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await fetchBenchmark200Data();
      setBenchmarkData(data);
    } catch (err) {
      setError(err.message || 'Failed to load 200 benchmark evaluation.');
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
      const res = await runBenchmark200(5);
      if (res && res.data) {
        setBenchmarkData(res.data);
      } else {
        await loadData();
      }
    } catch (err) {
      setError(err.message || '200 Benchmark execution failed.');
    } finally {
      setRunningLive(false);
    }
  };

  const records = benchmarkData?.records || [];
  const summary = benchmarkData?.summary || {};
  const table8 = benchmarkData?.table_8_ablation || null;
  const categorySummary = benchmarkData?.category_summary || [];
  const complexitySummary = benchmarkData?.complexity_summary || [];
  const blendedAnalysis = benchmarkData?.blended_analysis || {};

  // List of unique categories for filters
  const categoriesList = useMemo(() => {
    const setCats = new Set(records.map((r) => r.category).filter(Boolean));
    return Array.from(setCats);
  }, [records]);

  // Filtered records
  const filteredRecords = useMemo(() => {
    return records.filter((rec) => {
      // Blended toggle
      if (showBlendedOnly && !rec.is_blended) {
        return false;
      }
      // Category filter
      if (activeCategory !== 'ALL') {
        if (activeCategory === 'BLENDED') {
          if (!rec.is_blended) return false;
        } else if (rec.category !== activeCategory && rec.secondary_category !== activeCategory) {
          return false;
        }
      }
      // Complexity filter
      if (activeComplexity !== 'ALL') {
        if (activeComplexity === 'ES' && rec.complexity !== 'Easy Single-Chunk') return false;
        if (activeComplexity === 'HS' && rec.complexity !== 'Hard Single-Chunk') return false;
        if (activeComplexity === 'EM' && rec.complexity !== 'Easy Multi-Chunk') return false;
        if (activeComplexity === 'HM' && rec.complexity !== 'Hard Multi-Chunk') return false;
        if (activeComplexity === 'BLENDED' && !rec.is_blended) return false;
      }
      // Text search
      if (searchQuery.trim()) {
        const query = searchQuery.toLowerCase();
        const matchText =
          rec.id.toLowerCase().includes(query) ||
          rec.question.toLowerCase().includes(query) ||
          rec.category.toLowerCase().includes(query) ||
          (rec.secondary_category && rec.secondary_category.toLowerCase().includes(query)) ||
          rec.complexity.toLowerCase().includes(query) ||
          (rec.clinical_rationale && rec.clinical_rationale.toLowerCase().includes(query)) ||
          rec.expected_chunks.some((c) => c.chunk_id.toLowerCase().includes(query));
        if (!matchText) return false;
      }
      return true;
    });
  }, [records, activeCategory, activeComplexity, showBlendedOnly, searchQuery]);

  // Pagination slice
  const paginatedRecords = useMemo(() => {
    if (pageSize === -1) return filteredRecords;
    const start = (currentPage - 1) * pageSize;
    return filteredRecords.slice(start, start + pageSize);
  }, [filteredRecords, currentPage, pageSize]);

  const totalPages = pageSize === -1 ? 1 : Math.ceil(filteredRecords.length / pageSize);

  // Score badge helper (clean text, no excessive glow)
  const formatScore = (val) => (typeof val === 'number' ? val.toFixed(1) : val);

  const getScoreBadge = (score) => {
    if (score >= 75) {
      return (
        <span className="font-mono text-xs font-semibold text-emerald-400">
          {score.toFixed(1)}%
        </span>
      );
    }
    if (score >= 55) {
      return (
        <span className="font-mono text-xs font-medium text-amber-300">
          {score.toFixed(1)}%
        </span>
      );
    }
    return (
      <span className="font-mono text-xs font-medium text-slate-400">
        {score.toFixed(1)}%
      </span>
    );
  };

  const getComplexityBadge = (rec) => {
    if (rec.is_blended) {
      return (
        <span className="px-1.5 py-0.5 text-[10px] font-semibold rounded bg-purple-900/40 text-purple-300 border border-purple-700/50">
          Blended (2 Cats)
        </span>
      );
    }
    if (rec.complexity === 'Easy Single-Chunk') {
      return <span className="px-1.5 py-0.5 text-[10px] font-medium rounded bg-slate-800 text-sky-300 border border-slate-700">ES (1 Chunk)</span>;
    }
    if (rec.complexity === 'Hard Single-Chunk') {
      return <span className="px-1.5 py-0.5 text-[10px] font-medium rounded bg-slate-800 text-indigo-300 border border-slate-700">HS (1 Chunk)</span>;
    }
    if (rec.complexity === 'Easy Multi-Chunk') {
      return <span className="px-1.5 py-0.5 text-[10px] font-medium rounded bg-slate-800 text-amber-300 border border-slate-700">EM (2 Chunks)</span>;
    }
    return <span className="px-1.5 py-0.5 text-[10px] font-medium rounded bg-slate-800 text-rose-300 border border-slate-700">HM (3 Chunks)</span>;
  };

  return (
    <div className="flex-1 flex flex-col bg-slate-950 text-slate-200 overflow-y-auto">
      {/* Header Bar */}
      <div className="border-b border-slate-800 bg-slate-900 px-6 py-4 sticky top-0 z-20">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 max-w-7xl mx-auto w-full">
          <div>
            <div className="flex items-center gap-2">
              <h1 className="text-lg font-bold text-white tracking-tight">
                200-Question Oncology Retrieval & Blended Boundary Ablation
              </h1>
              <span className="px-2 py-0.5 rounded text-[11px] font-mono bg-slate-800 text-slate-300 border border-slate-700">
                N = 200 (180 Core + 20 Blended)
              </span>
              <span className="px-2 py-0.5 rounded text-[11px] font-mono bg-slate-800 text-emerald-400 border border-slate-700">
                Fixed K = 5
              </span>
            </div>
            <p className="text-xs text-slate-400 mt-1">
              Evaluating Hard Tagging vs. LAQA Vanilla vs. LAQA SoftBoost vs. RL Vanilla vs. RL + SoftBoost
            </p>
          </div>

          <div className="flex items-center gap-3">
            <button
              onClick={handleRunLive}
              disabled={runningLive}
              className={`flex items-center gap-1.5 px-3.5 py-1.5 rounded-md font-medium text-xs transition ${
                runningLive
                  ? 'bg-slate-800 text-slate-400 cursor-not-allowed'
                  : 'bg-emerald-600 hover:bg-emerald-500 text-white'
              }`}
            >
              {runningLive ? (
                <>
                  <RotateCcw className="w-3.5 h-3.5 animate-spin" />
                  Running 200 Questions...
                </>
              ) : (
                <>
                  <Play className="w-3.5 h-3.5 fill-current" />
                  Run Live Evaluation
                </>
              )}
            </button>

            <a
              href={getBenchmark200ExportUrl()}
              download="retrieval_benchmark_200_questions.csv"
              className="flex items-center gap-1.5 px-3.5 py-1.5 rounded-md font-medium text-xs bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition"
            >
              <Download className="w-3.5 h-3.5" />
              Download CSV
            </a>
          </div>
        </div>
      </div>

      {/* Main Body */}
      <div className="p-6 space-y-6 max-w-7xl mx-auto w-full">
        {/* Error Notification */}
        {error && (
          <div className="p-3 rounded-lg bg-red-950/40 border border-red-800/60 text-red-300 text-xs flex items-center justify-between">
            <div className="flex items-center gap-2">
              <AlertCircle className="w-4 h-4 text-red-400 flex-shrink-0" />
              <span>{error}</span>
            </div>
            <button onClick={loadData} className="underline hover:text-white">Retry</button>
          </div>
        )}

        {/* Loading Spinner */}
        {loading && !benchmarkData && (
          <div className="p-16 flex flex-col items-center justify-center space-y-3">
            <RotateCcw className="w-6 h-6 text-emerald-400 animate-spin" />
            <p className="text-xs text-slate-400">Loading benchmark evaluation across 200 questions...</p>
          </div>
        )}

        {benchmarkData && (
          <>
            {/* 1. Metric Overview Bar (Clean, Compact, Informative) */}
            <div className="grid grid-cols-2 md:grid-cols-5 gap-3 border border-slate-800 bg-slate-900/60 rounded-lg p-3 text-xs">
              {/* Hard Tagging */}
              <div className="border-r border-slate-800/80 pr-3">
                <span className="text-[11px] text-slate-400 block font-medium">Hard Metadata Tagging</span>
                <span className="text-xl font-bold font-mono text-rose-300 mt-1 block">
                  {formatScore(summary.avg_hard_tagging)}%
                </span>
                <span className="text-[10px] text-slate-500">Chroma filtered search</span>
              </div>

              {/* LAQA Vanilla */}
              <div className="border-r border-slate-800/80 pr-3">
                <span className="text-[11px] text-slate-400 block font-medium">LAQA No Tags (Vanilla)</span>
                <span className="text-xl font-bold font-mono text-slate-300 mt-1 block">
                  {formatScore(summary.avg_laqa_vanilla)}%
                </span>
                <span className="text-[10px] text-slate-500">Pure dense vector baseline</span>
              </div>

              {/* LAQA + SoftBoost */}
              <div className="border-r border-slate-800/80 pr-3">
                <span className="text-[11px] text-cyan-400 block font-medium">LAQA + SoftBoost</span>
                <span className="text-xl font-bold font-mono text-cyan-300 mt-1 block">
                  {formatScore(summary.avg_laqa_softboost)}%
                </span>
                <span className="text-[10px] text-cyan-400 font-mono font-medium">
                  +{formatScore(summary.softboost_marginal_gain)} pts vs Vanilla
                </span>
              </div>

              {/* RL Vanilla */}
              <div className="border-r border-slate-800/80 pr-3">
                <span className="text-[11px] text-amber-400 block font-medium">RL Vanilla (RRR+RRF)</span>
                <span className="text-xl font-bold font-mono text-amber-300 mt-1 block">
                  {formatScore(summary.avg_rl_vanilla)}%
                </span>
                <span className="text-[10px] text-amber-400 font-mono font-medium">
                  +{formatScore(summary.rl_marginal_gain)} pts vs Vanilla
                </span>
              </div>

              {/* Full System */}
              <div>
                <span className="text-[11px] text-emerald-400 block font-medium">Full HM-RAG System</span>
                <span className="text-xl font-bold font-mono text-emerald-400 mt-1 block">
                  {formatScore(summary.avg_rl_softboost)}%
                </span>
                <span className="text-[10px] text-emerald-400 font-mono font-medium">
                  +{formatScore(summary.overall_system_gain)} pts total lift
                </span>
              </div>
            </div>

            {/* 2. Scientific Table 8 Ablation Matrix */}
            {table8 && (
              <div className="border border-slate-800 bg-slate-900/80 rounded-lg overflow-hidden">
                <div className="px-4 py-3 border-b border-slate-800 flex items-center justify-between bg-slate-900">
                  <div className="flex items-center gap-2">
                    <Award className="w-4 h-4 text-emerald-400" />
                    <h2 className="text-xs font-bold text-white uppercase tracking-wider">
                      {table8.title}
                    </h2>
                  </div>
                  <span className="text-[11px] text-slate-400 font-mono">
                    200 Questions (K=5)
                  </span>
                </div>

                <div className="overflow-x-auto">
                  <table className="w-full text-left text-xs">
                    <thead>
                      <tr className="border-b border-slate-800 bg-slate-950 text-slate-400 uppercase tracking-wider text-[11px]">
                        <th className="py-2.5 px-4 font-semibold">Metric Family</th>
                        <th className="py-2.5 px-4 font-semibold">Metric</th>
                        <th className="py-2.5 px-4 text-emerald-400 font-bold bg-emerald-950/20">
                          Full HM-RAG (RL + SoftBoost)
                        </th>
                        <th className="py-2.5 px-4 text-slate-300 font-semibold">
                          w/o LAQA (RL Vanilla)
                        </th>
                        <th className="py-2.5 px-4 text-slate-300 font-semibold">
                          w/o RL (LAQA SoftBoost)
                        </th>
                        <th className="py-2.5 px-4 text-slate-400 font-semibold">
                          w/o RAG (LAQA Vanilla)
                        </th>
                        <th className="py-2.5 px-4 text-rose-400 font-semibold bg-rose-950/10">
                          Hard Metadata Tagging
                        </th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-800/80 font-mono text-[11px]">
                      {table8.metrics.map((m, idx) => (
                        <tr key={idx} className="hover:bg-slate-800/40">
                          <td className="py-2 px-4 text-slate-400 font-sans">{m.family}</td>
                          <td className="py-2 px-4 text-slate-200 font-sans font-medium">{m.metric}</td>
                          <td className="py-2 px-4 font-bold text-emerald-400 bg-emerald-950/20">{m.full_hm_rag}</td>
                          <td className="py-2 px-4 text-amber-300">{m.without_laqa}</td>
                          <td className="py-2 px-4 text-cyan-300">{m.without_rl}</td>
                          <td className="py-2 px-4 text-slate-400">{m.without_rag}</td>
                          <td className="py-2 px-4 text-rose-300 bg-rose-950/10">{m.hard_tagging || '—'}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* 3. Three Stacked Graphs (Clean, Informative, Data-Focused) */}
            <div className="space-y-4">
              {/* Stacked Graph 1: Category Comparison (All 27 Categories + Blended Boundary) */}
              <div className="border border-slate-800 bg-slate-900/80 rounded-lg p-5">
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3 mb-4">
                  <div>
                    <span className="text-[10px] font-mono text-emerald-400 uppercase tracking-wider block font-bold">
                      GRAPH 1 OF 3: CATEGORY RETRIEVAL ACCURACY
                    </span>
                    <h3 className="text-sm font-bold text-white">
                      Performance Across All 27 Categories + Blended Cross-Category Pairs
                    </h3>
                  </div>
                  {/* Legend */}
                  <div className="flex items-center gap-3 text-[11px]">
                    <span className="flex items-center gap-1 text-slate-400"><span className="w-2.5 h-2.5 rounded-sm bg-slate-600 inline-block"></span> Vanilla</span>
                    <span className="flex items-center gap-1 text-cyan-300"><span className="w-2.5 h-2.5 rounded-sm bg-cyan-500 inline-block"></span> LAQA+SB</span>
                    <span className="flex items-center gap-1 text-amber-300"><span className="w-2.5 h-2.5 rounded-sm bg-amber-500 inline-block"></span> RL-V</span>
                    <span className="flex items-center gap-1 text-emerald-400 font-bold"><span className="w-2.5 h-2.5 rounded-sm bg-emerald-400 inline-block"></span> Full System</span>
                  </div>
                </div>

                {/* Categories Bar Chart */}
                <div className="space-y-2 max-h-[460px] overflow-y-auto pr-2">
                  {categorySummary.map((cat, idx) => (
                    <div key={idx} className="py-1 border-b border-slate-800/40 last:border-0 text-xs">
                      <div className="flex items-center justify-between text-[11px] mb-1">
                        <span className="font-medium text-slate-300">
                          {idx + 1}. {cat.category}
                        </span>
                        <div className="flex items-center gap-2 font-mono text-[10px]">
                          <span className="text-slate-400">V: {cat.laqa_vanilla}%</span>
                          <span className="text-cyan-400">SB: {cat.laqa_softboost}%</span>
                          <span className="text-amber-400">RL: {cat.rl_vanilla}%</span>
                          <span className="text-emerald-400 font-bold">Full: {cat.rl_softboost}%</span>
                        </div>
                      </div>
                      <div className="grid grid-cols-4 gap-1.5 h-2 bg-slate-950 rounded overflow-hidden p-0.5 border border-slate-800/60">
                        <div style={{ width: `${cat.laqa_vanilla}%` }} className="h-full bg-slate-600 rounded-sm"></div>
                        <div style={{ width: `${cat.laqa_softboost}%` }} className="h-full bg-cyan-500 rounded-sm"></div>
                        <div style={{ width: `${cat.rl_vanilla}%` }} className="h-full bg-amber-500 rounded-sm"></div>
                        <div style={{ width: `${cat.rl_softboost}%` }} className="h-full bg-emerald-400 rounded-sm font-bold"></div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Stacked Graph 2: Complexity Breakdown (ES, HS, EM, HM, Blended) */}
              <div className="border border-slate-800 bg-slate-900/80 rounded-lg p-5">
                <div className="border-b border-slate-800 pb-3 mb-4">
                  <span className="text-[10px] font-mono text-cyan-400 uppercase tracking-wider block font-bold">
                    GRAPH 2 OF 3: COMPLEXITY RESILIENCE
                  </span>
                  <h3 className="text-sm font-bold text-white">
                    Score Breakdown: Single-Chunk vs. Multi-Chunk vs. Blended Boundary
                  </h3>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-5 gap-3">
                  {complexitySummary.map((comp, idx) => (
                    <div key={idx} className="bg-slate-950 border border-slate-800 rounded p-3 text-xs">
                      <div className="flex items-center justify-between mb-2">
                        <span className="font-bold text-white text-[11px]">{comp.complexity}</span>
                        <span className="font-mono text-[10px] text-emerald-400">+{comp.net_lift}%</span>
                      </div>
                      <div className="space-y-1.5 font-mono text-[10px]">
                        <div className="flex justify-between text-slate-400">
                          <span>Hard Tagging</span>
                          <span>{comp.hard_tagging}%</span>
                        </div>
                        <div className="flex justify-between text-slate-300">
                          <span>Vanilla No Tags</span>
                          <span>{comp.laqa_vanilla}%</span>
                        </div>
                        <div className="flex justify-between text-cyan-300">
                          <span>LAQA + SoftBoost</span>
                          <span>{comp.laqa_softboost}%</span>
                        </div>
                        <div className="flex justify-between text-amber-300">
                          <span>RL Vanilla</span>
                          <span>{comp.rl_vanilla}%</span>
                        </div>
                        <div className="flex justify-between text-emerald-400 font-bold border-t border-slate-800 pt-1">
                          <span>Full System</span>
                          <span>{comp.rl_softboost}%</span>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Stacked Graph 3: Dedicated Tagging Penalty Analysis (The 20 Blended Questions) */}
              <div className="border border-purple-900/50 bg-slate-900/80 rounded-lg p-5">
                <div className="border-b border-slate-800 pb-3 mb-4 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                  <div>
                    <span className="text-[10px] font-mono text-purple-400 uppercase tracking-wider block font-bold">
                      GRAPH 3 OF 3: THE TAGGING PENALTY STRESS TEST (20 BLENDED QUESTIONS)
                    </span>
                    <h3 className="text-sm font-bold text-white flex items-center gap-1.5">
                      <AlertTriangle className="w-4 h-4 text-amber-400" />
                      Does Metadata Tagging Reduce Metrics on Cross-Category Queries?
                    </h3>
                  </div>
                  <div className="text-xs font-mono text-purple-300 bg-purple-950/60 px-2.5 py-1 rounded border border-purple-800/60">
                    Mean Tagging Penalty Avoided: +{blendedAnalysis.mean_tagging_penalty || '0.0'} pts
                  </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs mb-4">
                  <div className="bg-slate-950 border border-red-900/40 rounded p-3">
                    <span className="text-[11px] text-slate-400 block font-medium">1. Hard Metadata Tagging</span>
                    <span className="text-2xl font-black font-mono text-rose-400 block mt-1">
                      {blendedAnalysis.avg_hard_tagging}%
                    </span>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Constraining search to Category 1 drops the evidence chunk in Category 2, causing severe recall failure.
                    </p>
                  </div>

                  <div className="bg-slate-950 border border-slate-800 rounded p-3">
                    <span className="text-[11px] text-slate-400 block font-medium">2. LAQA Vanilla (No Tags)</span>
                    <span className="text-2xl font-black font-mono text-slate-300 block mt-1">
                      {blendedAnalysis.avg_laqa_vanilla}%
                    </span>
                    <p className="text-[11px] text-slate-400 mt-1">
                      Unfiltered search preserves both chunks, but noise from unrelated chunks limits precision.
                    </p>
                  </div>

                  <div className="bg-slate-950 border border-emerald-900/40 rounded p-3">
                    <span className="text-[11px] text-emerald-400 block font-medium">3. Soft Boosting Solution</span>
                    <span className="text-2xl font-black font-mono text-emerald-400 block mt-1">
                      {blendedAnalysis.avg_laqa_softboost}%
                    </span>
                    <p className="text-[11px] text-slate-300 mt-1">
                      Continuous affinity rewards both categories without hard cuts, delivering optimal boundary recall.
                    </p>
                  </div>
                </div>

                {/* Boundary Pairs Table */}
                <div className="border border-slate-800 rounded overflow-hidden">
                  <div className="px-3 py-2 bg-slate-950 border-b border-slate-800 text-[11px] font-semibold text-slate-400 uppercase tracking-wider">
                    20 Blended Boundary Pairs: Hard Tagging vs. Soft Boosting Scores
                  </div>
                  <div className="max-h-60 overflow-y-auto divide-y divide-slate-800/60 font-mono text-xs">
                    {records.filter(r => r.is_blended).map((rec, idx) => (
                      <div key={rec.id} className="px-3 py-2 flex items-center justify-between hover:bg-slate-800/40">
                        <div className="flex items-center gap-2">
                          <span className="text-slate-500 text-[11px]">#{idx + 1}</span>
                          <span className="font-bold text-white text-[11px]">{rec.category} × {rec.secondary_category}</span>
                          <span className="text-slate-400 font-sans text-[11px] truncate max-w-sm">"{rec.question}"</span>
                        </div>
                        <div className="flex items-center gap-3 text-xs">
                          <span className="text-rose-400">Tagging: {rec.score_hard_tagging}%</span>
                          <span className="text-slate-400">Vanilla: {rec.score_laqa_vanilla}%</span>
                          <span className="text-cyan-300 font-bold">SoftBoost: {rec.score_laqa_softboost}%</span>
                          <span className={`px-1.5 py-0.5 rounded text-[10px] font-bold ${
                            rec.tagging_penalty > 0 ? 'bg-purple-900/40 text-purple-300 border border-purple-700/50' : 'bg-slate-800 text-slate-400'
                          }`}>
                            +{rec.tagging_penalty} pts penalty avoided
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>

            {/* 4. Compact 200-Question Excel Data Grid */}
            <div className="border border-slate-800 bg-slate-900/80 rounded-lg overflow-hidden">
              {/* Table Controls */}
              <div className="p-3 border-b border-slate-800 bg-slate-900 space-y-3">
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div className="flex items-center gap-2">
                    <FileSpreadsheet className="w-4 h-4 text-emerald-400" />
                    <h2 className="text-xs font-bold text-white uppercase tracking-wider">
                      200-Question Benchmark Dataset Grid
                    </h2>
                    <span className="text-xs text-slate-400 font-mono">
                      (Showing {filteredRecords.length} of 200)
                    </span>
                  </div>

                  {/* Search */}
                  <div className="relative w-full sm:w-72">
                    <Search className="w-3.5 h-3.5 text-slate-400 absolute left-2.5 top-2" />
                    <input
                      type="text"
                      placeholder="Search question, chunk, category..."
                      value={searchQuery}
                      onChange={(e) => {
                        setSearchQuery(e.target.value);
                        setCurrentPage(1);
                      }}
                      className="w-full pl-8 pr-3 py-1 bg-slate-950 border border-slate-700 rounded text-xs text-white placeholder-slate-500 focus:outline-none focus:border-emerald-500"
                    />
                  </div>
                </div>

                {/* Filters */}
                <div className="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/60 text-xs">
                  {/* Category Filter Pills */}
                  <div className="flex items-center gap-1 overflow-x-auto pb-1 max-w-2xl scrollbar-thin">
                    <button
                      onClick={() => { setActiveCategory('ALL'); setCurrentPage(1); }}
                      className={`px-2 py-0.5 rounded text-[11px] font-medium whitespace-nowrap ${
                        activeCategory === 'ALL' && !showBlendedOnly ? 'bg-slate-200 text-slate-950 font-bold' : 'bg-slate-800 text-slate-300'
                      }`}
                    >
                      All (200)
                    </button>
                    <button
                      onClick={() => {
                        setActiveCategory('BLENDED');
                        setShowBlendedOnly(true);
                        setCurrentPage(1);
                      }}
                      className={`px-2 py-0.5 rounded text-[11px] font-medium whitespace-nowrap ${
                        showBlendedOnly ? 'bg-purple-600 text-white font-bold' : 'bg-purple-950/60 text-purple-300 border border-purple-800/60'
                      }`}
                    >
                      Blended Boundary Only (20)
                    </button>
                    {categoriesList.map((cat) => (
                      <button
                        key={cat}
                        onClick={() => {
                          setActiveCategory(cat);
                          setShowBlendedOnly(false);
                          setCurrentPage(1);
                        }}
                        className={`px-2 py-0.5 rounded text-[11px] font-medium whitespace-nowrap ${
                          activeCategory === cat && !showBlendedOnly ? 'bg-emerald-600 text-white font-bold' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
                        }`}
                      >
                        {cat}
                      </button>
                    ))}
                  </div>

                  {/* Rows Selector */}
                  <div className="flex items-center gap-2 text-xs text-slate-400">
                    <span>Rows:</span>
                    <select
                      value={pageSize}
                      onChange={(e) => {
                        setPageSize(Number(e.target.value));
                        setCurrentPage(1);
                      }}
                      className="bg-slate-950 border border-slate-700 rounded px-1.5 py-0.5 text-xs text-white"
                    >
                      <option value={25}>25</option>
                      <option value={50}>50</option>
                      <option value={100}>100</option>
                      <option value={-1}>All 200</option>
                    </select>
                  </div>
                </div>
              </div>

              {/* Excel Table */}
              <div className="overflow-x-auto max-h-[600px] overflow-y-auto">
                <table className="w-full text-left text-xs border-collapse">
                  <thead className="sticky top-0 bg-slate-950 z-10 border-b border-slate-800 text-slate-400 text-[11px] font-semibold uppercase tracking-wider">
                    <tr>
                      <th className="py-2.5 px-3 text-center w-10">#</th>
                      <th className="py-2.5 px-3">ID</th>
                      <th className="py-2.5 px-3">Category</th>
                      <th className="py-2.5 px-3">Complexity</th>
                      <th className="py-2.5 px-4 min-w-[240px]">Question Text</th>
                      <th className="py-2.5 px-3 text-right">Hard Tagging</th>
                      <th className="py-2.5 px-3 text-right">LAQA Vanilla</th>
                      <th className="py-2.5 px-3 text-right text-cyan-300">LAQA+SB</th>
                      <th className="py-2.5 px-3 text-right text-amber-300">RL Vanilla</th>
                      <th className="py-2.5 px-3 text-right text-emerald-400 font-bold bg-emerald-950/20">Full System</th>
                      <th className="py-2.5 px-3 text-center">Net Lift</th>
                      <th className="py-2.5 px-3 text-center">Action</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-sans">
                    {paginatedRecords.map((r, idx) => {
                      const rowNum = pageSize === -1 ? idx + 1 : (currentPage - 1) * pageSize + idx + 1;
                      return (
                        <tr
                          key={r.id}
                          onClick={() => setSelectedRecord(r)}
                          className="hover:bg-slate-800/40 cursor-pointer transition text-xs"
                        >
                          <td className="py-2 px-3 text-center font-mono text-slate-500 text-[11px]">
                            {rowNum}
                          </td>
                          <td className="py-2 px-3 font-mono font-medium text-slate-300 whitespace-nowrap">
                            {r.id}
                          </td>
                          <td className="py-2 px-3 whitespace-nowrap">
                            <span className="font-medium text-slate-200">
                              {r.category}
                            </span>
                            {r.secondary_category && (
                              <span className="block text-[10px] text-purple-300">
                                × {r.secondary_category}
                              </span>
                            )}
                          </td>
                          <td className="py-2 px-3 whitespace-nowrap">
                            {getComplexityBadge(r)}
                          </td>
                          <td className="py-2 px-4 text-slate-300">
                            <div className="line-clamp-2" title={r.question}>
                              {r.question}
                            </div>
                          </td>
                          <td className="py-2 px-3 text-right font-mono text-rose-300">
                            {getScoreBadge(r.score_hard_tagging)}
                          </td>
                          <td className="py-2 px-3 text-right font-mono text-slate-300">
                            {getScoreBadge(r.score_laqa_vanilla)}
                          </td>
                          <td className="py-2 px-3 text-right font-mono text-cyan-300">
                            {getScoreBadge(r.score_laqa_softboost)}
                          </td>
                          <td className="py-2 px-3 text-right font-mono text-amber-300">
                            {getScoreBadge(r.score_rl_vanilla)}
                          </td>
                          <td className="py-2 px-3 text-right font-mono bg-emerald-950/20 font-bold text-emerald-400">
                            {getScoreBadge(r.score_rl_softboost)}
                          </td>
                          <td className="py-2 px-3 text-center font-mono text-[11px] font-bold">
                            <span className={r.total_system_lift > 0 ? 'text-emerald-400' : 'text-slate-500'}>
                              +{r.total_system_lift}
                            </span>
                          </td>
                          <td className="py-2 px-3 text-center">
                            <button
                              onClick={(e) => {
                                e.stopPropagation();
                                setSelectedRecord(r);
                              }}
                              className="px-2 py-0.5 rounded text-[11px] bg-slate-800 hover:bg-emerald-600 hover:text-white text-slate-300"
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

              {/* Pagination */}
              {totalPages > 1 && (
                <div className="p-3 border-t border-slate-800 bg-slate-900 flex items-center justify-between text-xs text-slate-400">
                  <div>
                    Showing {(currentPage - 1) * pageSize + 1} to {Math.min(currentPage * pageSize, filteredRecords.length)} of {filteredRecords.length}
                  </div>
                  <div className="flex items-center gap-2">
                    <button
                      onClick={() => setCurrentPage((p) => Math.max(1, p - 1))}
                      disabled={currentPage === 1}
                      className="px-2.5 py-1 rounded bg-slate-800 text-slate-300 disabled:opacity-40"
                    >
                      Prev
                    </button>
                    <span className="font-mono text-slate-300">
                      Page {currentPage} / {totalPages}
                    </span>
                    <button
                      onClick={() => setCurrentPage((p) => Math.min(totalPages, p + 1))}
                      disabled={currentPage === totalPages}
                      className="px-2.5 py-1 rounded bg-slate-800 text-slate-300 disabled:opacity-40"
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

      {/* Drill-down Inspection Modal */}
      {selectedRecord && (
        <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex justify-end">
          <div className="w-full max-w-xl bg-slate-900 border-l border-slate-800 h-full overflow-y-auto flex flex-col p-6 space-y-5 text-xs">
            <div className="flex items-start justify-between border-b border-slate-800 pb-4">
              <div>
                <div className="flex items-center gap-2">
                  <span className="font-mono font-bold text-emerald-400">{selectedRecord.id}</span>
                  <span className="px-2 py-0.5 rounded text-[10px] bg-slate-800 text-slate-300 border border-slate-700">
                    {selectedRecord.category}
                  </span>
                  {selectedRecord.is_blended && (
                    <span className="px-2 py-0.5 rounded text-[10px] bg-purple-950 text-purple-300 border border-purple-800">
                      Blended with {selectedRecord.secondary_category}
                    </span>
                  )}
                </div>
                <h3 className="text-sm font-bold text-white mt-2 leading-relaxed">
                  {selectedRecord.question}
                </h3>
              </div>
              <button
                onClick={() => setSelectedRecord(null)}
                className="p-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-400 hover:text-white"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            {/* Scores comparison */}
            <div>
              <span className="text-slate-400 font-semibold uppercase text-[10px] block mb-2">Scores Comparison (0-100)</span>
              <div className="grid grid-cols-5 gap-2 font-mono text-center">
                <div className="p-2 rounded bg-slate-950 border border-slate-800">
                  <span className="text-[10px] text-slate-500 block">Tagging</span>
                  <span className="text-sm font-bold text-rose-300">{selectedRecord.score_hard_tagging}%</span>
                </div>
                <div className="p-2 rounded bg-slate-950 border border-slate-800">
                  <span className="text-[10px] text-slate-500 block">Vanilla</span>
                  <span className="text-sm font-bold text-slate-300">{selectedRecord.score_laqa_vanilla}%</span>
                </div>
                <div className="p-2 rounded bg-slate-950 border border-slate-800">
                  <span className="text-[10px] text-cyan-400 block">SoftBoost</span>
                  <span className="text-sm font-bold text-cyan-300">{selectedRecord.score_laqa_softboost}%</span>
                </div>
                <div className="p-2 rounded bg-slate-950 border border-slate-800">
                  <span className="text-[10px] text-amber-400 block">RL Vanilla</span>
                  <span className="text-sm font-bold text-amber-300">{selectedRecord.score_rl_vanilla}%</span>
                </div>
                <div className="p-2 rounded bg-emerald-950/30 border border-emerald-800/40">
                  <span className="text-[10px] text-emerald-400 block font-bold">Full System</span>
                  <span className="text-sm font-bold text-emerald-400">{selectedRecord.score_rl_softboost}%</span>
                </div>
              </div>
              {selectedRecord.is_blended && (
                <div className="mt-2 text-[11px] font-mono text-purple-300 bg-purple-950/40 p-2 rounded border border-purple-800/40">
                  ⚠️ Hard Tagging Penalty: Dropped by {selectedRecord.tagging_penalty} pts compared to Soft Boosting.
                </div>
              )}
            </div>

            {/* Expected Chunks */}
            <div>
              <span className="text-slate-400 font-semibold uppercase text-[10px] block mb-2">Expected Guideline Chunks</span>
              <div className="space-y-1.5 font-mono">
                {selectedRecord.expected_chunks.map((ec, i) => (
                  <div key={i} className="p-2 rounded bg-slate-950 border border-slate-800 flex items-center justify-between">
                    <div>
                      <span className="font-bold text-emerald-400">{ec.chunk_id}</span>
                      <span className="text-[10px] text-slate-400 block">{ec.role}</span>
                    </div>
                    <span className="text-xs text-slate-300 bg-slate-800 px-1.5 py-0.5 rounded">
                      Weight: {Math.round(ec.weight * 100)}%
                    </span>
                  </div>
                ))}
              </div>
            </div>

            {/* RL Rewritten Query */}
            {selectedRecord.rl_rewritten_query && (
              <div>
                <span className="text-slate-400 font-semibold uppercase text-[10px] block mb-1">RL Reformulated Query</span>
                <p className="p-2.5 rounded bg-slate-950 border border-slate-800 text-amber-200 font-mono text-[11px]">
                  "{selectedRecord.rl_rewritten_query}"
                </p>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

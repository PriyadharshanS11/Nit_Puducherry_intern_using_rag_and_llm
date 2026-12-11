import React from 'react';
import { BarChart3, Clock, CheckCircle2, FileSpreadsheet } from 'lucide-react';

export default function BenchmarkPlaceholder() {
  return (
    <div className="max-w-4xl mx-auto py-12 px-4 sm:px-6">
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-8 sm:p-12 text-center shadow-xl">
        
        <div className="w-16 h-16 rounded-2xl bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center text-white mx-auto mb-6 shadow-lg shadow-blue-500/20">
          <BarChart3 className="w-8 h-8" />
        </div>

        <div className="inline-flex items-center space-x-1.5 px-3 py-1 rounded-full bg-blue-500/10 text-blue-400 border border-blue-500/20 text-xs font-semibold mb-4">
          <Clock className="w-3.5 h-3.5" />
          <span>Awaiting Clearance</span>
        </div>

        <h2 className="text-2xl font-bold text-white mb-3">
          20-Question Retrieval Benchmarking Studio
        </h2>
        
        <p className="text-sm text-slate-400 max-w-xl mx-auto leading-relaxed mb-8">
          This window is prepared for the reverse-engineered 20-question benchmark comparing
          <strong className="text-slate-200"> Standard LAQA Retrieval</strong> against
          <strong className="text-emerald-400"> RL Query Rewriter (RRR + RRF)</strong>.
        </p>

        {/* Planned Evaluation Modules Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-left max-w-2xl mx-auto mb-8">
          <div className="p-4 rounded-xl border border-slate-800 bg-slate-950/60">
            <div className="flex items-center space-x-2 text-xs font-bold text-blue-400 mb-1">
              <CheckCircle2 className="w-4 h-4" />
              <span>1. Single-Chunk Retrieval (6 Questions)</span>
            </div>
            <p className="text-xs text-slate-400">
              3 direct questions and 3 nuanced questions mapped to 1 specific chunk (n=1, weight 100%).
            </p>
          </div>

          <div className="p-4 rounded-xl border border-slate-800 bg-slate-950/60">
            <div className="flex items-center space-x-2 text-xs font-bold text-indigo-400 mb-1">
              <CheckCircle2 className="w-4 h-4" />
              <span>2. Multi-Chunk Synthesis (6 Questions)</span>
            </div>
            <p className="text-xs text-slate-400">
              3 direct and 3 nuanced queries requiring 2 &le; n &le; 5 distinct chunks with percentage weights.
            </p>
          </div>

          <div className="p-4 rounded-xl border border-slate-800 bg-slate-950/60">
            <div className="flex items-center space-x-2 text-xs font-bold text-amber-400 mb-1">
              <CheckCircle2 className="w-4 h-4" />
              <span>3. Emotional Queries (6 Questions)</span>
            </div>
            <p className="text-xs text-slate-400">
              4 grounded guideline questions with empathy + 2 pure emotional distress questions requiring 0 chunks.
            </p>
          </div>

          <div className="p-4 rounded-xl border border-slate-800 bg-slate-950/60">
            <div className="flex items-center space-x-2 text-xs font-bold text-emerald-400 mb-1">
              <CheckCircle2 className="w-4 h-4" />
              <span>4. Hinglish Queries (2 Questions)</span>
            </div>
            <p className="text-xs text-slate-400">
              1 direct and 1 nuanced Romanized Hindi-English code-mixed clinical question.
            </p>
          </div>
        </div>

        <div className="p-4 rounded-xl bg-slate-950 border border-slate-800 max-w-xl mx-auto flex items-center justify-center space-x-3 text-xs text-slate-400">
          <FileSpreadsheet className="w-5 h-5 text-emerald-400 shrink-0" />
          <span>Interactive Excel-like data grid, exact/soft scoring [0-1], and CSV export will deploy here next.</span>
        </div>

      </div>
    </div>
  );
}

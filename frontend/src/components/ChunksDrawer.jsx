import React from 'react';
import { X, BookOpen, Layers, Award, FileText, Pill, Compass } from 'lucide-react';

export default function ChunksDrawer({ isOpen, onClose, chunks, diagnostics }) {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex justify-end bg-slate-950/70 backdrop-blur-sm transition-opacity">
      <div className="w-full max-w-2xl bg-slate-900 border-l border-slate-800 p-6 shadow-2xl flex flex-col h-full overflow-hidden">
        
        {/* Drawer Header */}
        <div className="flex items-center justify-between pb-4 border-b border-slate-800">
          <div className="flex items-center space-x-2.5">
            <div className="w-8 h-8 rounded-lg bg-blue-500/10 border border-blue-500/20 flex items-center justify-center text-blue-400">
              <Layers className="w-4 h-4" />
            </div>
            <div>
              <h2 className="text-base font-bold text-white">Retrieved Evidence Chunks ({chunks?.length || 0})</h2>
              <p className="text-xs text-slate-400">
                Ranked order surfaced from 11,039 indexed oncology guidelines
              </p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 transition"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Diagnostics Summary Header */}
        {diagnostics && (
          <div className="my-4 p-3 rounded-xl bg-slate-950/80 border border-slate-800/80 text-xs text-slate-300 flex flex-wrap items-center gap-3">
            <span className="font-semibold text-white">Engine:</span>
            <span className="px-2 py-0.5 rounded bg-blue-500/10 text-blue-400 border border-blue-500/20 font-mono">
              {diagnostics.mode}
            </span>

            {diagnostics.timing && (
              <>
                <span className="text-slate-600">|</span>
                <span>Search: <strong className="text-white">{diagnostics.timing.retrieval_ms}ms</strong></span>
                <span className="text-slate-600">|</span>
                <span>Total: <strong className="text-white">{diagnostics.timing.total_ms}ms</strong></span>
              </>
            )}

            {diagnostics.rewritten_query && (
              <div className="w-full mt-2 pt-2 border-t border-slate-800 text-[11px] text-slate-400">
                <span className="text-emerald-400 font-semibold">RL Reformulation: </span>
                <span className="italic text-slate-300">"{diagnostics.rewritten_query}"</span>
              </div>
            )}
          </div>
        )}

        {/* Chunks List */}
        <div className="flex-1 overflow-y-auto space-y-4 pr-1">
          {(!chunks || chunks.length === 0) ? (
            <div className="text-center py-12 text-slate-500 text-sm">
              No evidence chunks available.
            </div>
          ) : (
            chunks.map((chunk) => {
              const simPct = chunk.similarity_pct || (chunk.similarity_score * 100);
              const rankColor =
                chunk.rank === 1 ? 'border-amber-500/50 bg-amber-500/5' :
                chunk.rank === 2 ? 'border-blue-500/50 bg-blue-500/5' :
                'border-slate-800 bg-slate-950/40';

              return (
                <div
                  key={chunk.chunk_id || chunk.rank}
                  className={`p-4 rounded-xl border transition-all ${rankColor}`}
                >
                  {/* Top Bar: Rank & Similarity */}
                  <div className="flex items-center justify-between mb-2">
                    <div className="flex items-center space-x-2">
                      <span className="px-2 py-0.5 rounded-md bg-slate-800 text-slate-200 text-xs font-mono font-bold flex items-center space-x-1">
                        <Award className="w-3.5 h-3.5 text-blue-400" />
                        <span>Rank #{chunk.rank}</span>
                      </span>
                      <span className="text-xs text-slate-400 font-mono">
                        ID: {chunk.chunk_id}
                      </span>
                    </div>

                    <div className="flex items-center space-x-2">
                      <div className="text-right">
                        <span className="text-xs font-bold text-emerald-400 font-mono">
                          {simPct.toFixed(1)}% Match
                        </span>
                      </div>
                    </div>
                  </div>

                  {/* Document & Citation */}
                  <div className="text-xs font-semibold text-slate-200 mb-1 flex items-center space-x-1.5">
                    <BookOpen className="w-3.5 h-3.5 text-blue-400 shrink-0" />
                    <span>{chunk.source_document}</span>
                    <span className="text-slate-500 font-normal">({chunk.source_page})</span>
                  </div>

                  <div className="text-[11px] text-slate-400 mb-2.5 flex items-center space-x-1.5">
                    <Compass className="w-3 h-3 text-slate-500 shrink-0" />
                    <span>Section: <strong>{chunk.section_heading}</strong></span>
                  </div>

                  {/* Badges for entities */}
                  <div className="flex flex-wrap gap-1.5 mb-3">
                    {chunk.cancer_type && (
                      <span className="px-2 py-0.5 rounded bg-blue-500/10 text-blue-400 border border-blue-500/20 text-[10px]">
                        🧬 {chunk.cancer_type}
                      </span>
                    )}
                    {chunk.clinical_stage && chunk.clinical_stage !== 'Not Specified' && (
                      <span className="px-2 py-0.5 rounded bg-indigo-500/10 text-indigo-300 border border-indigo-500/20 text-[10px]">
                        📍 {chunk.clinical_stage}
                      </span>
                    )}
                    {chunk.drugs_mentioned && chunk.drugs_mentioned !== 'None' && (
                      <span className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-300 border border-emerald-500/20 text-[10px] flex items-center space-x-1">
                        <Pill className="w-3 h-3" />
                        <span>{chunk.drugs_mentioned}</span>
                      </span>
                    )}
                  </div>

                  {/* Excerpt Text */}
                  <div className="p-3 rounded-lg bg-slate-950 border border-slate-800/80 text-xs text-slate-300 leading-relaxed font-sans font-light">
                    {chunk.text}
                  </div>
                </div>
              );
            })
          )}
        </div>

        {/* Footer */}
        <div className="pt-4 border-t border-slate-800 flex justify-end">
          <button
            onClick={onClose}
            className="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-sm font-medium text-white transition"
          >
            Close Chunks
          </button>
        </div>

      </div>
    </div>
  );
}

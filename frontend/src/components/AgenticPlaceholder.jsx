import React from 'react';
import { Bot, Network, ShieldCheck, GitMerge } from 'lucide-react';

export default function AgenticPlaceholder() {
  return (
    <div className="max-w-4xl mx-auto py-16 px-4 sm:px-6">
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-8 sm:p-12 text-center shadow-xl">
        
        <div className="w-16 h-16 rounded-2xl bg-gradient-to-tr from-purple-600 via-indigo-600 to-blue-500 flex items-center justify-center text-white mx-auto mb-6 shadow-lg shadow-purple-500/20">
          <Bot className="w-8 h-8" />
        </div>

        <div className="inline-flex items-center space-x-1.5 px-3 py-1 rounded-full bg-purple-500/10 text-purple-400 border border-purple-500/20 text-xs font-semibold mb-4">
          <Network className="w-3.5 h-3.5" />
          <span>Phase 2 — Multi-Agent Consensus</span>
        </div>

        <h2 className="text-2xl font-bold text-white mb-3">
          Agentic AI Clinical Orchestration Engine
        </h2>
        
        <p className="text-sm text-slate-400 max-w-lg mx-auto leading-relaxed mb-8">
          This window is reserved for the upcoming multi-agent system.
          It will orchestrate specialized autonomous agents to collaboratively review complex oncological cases.
        </p>

        {/* Future Architecture Modules */}
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 text-left max-w-2xl mx-auto">
          <div className="p-4 rounded-xl border border-slate-800 bg-slate-950/60">
            <div className="text-xs font-bold text-purple-400 mb-1 flex items-center space-x-1.5">
              <Bot className="w-4 h-4" />
              <span>Triage Agent</span>
            </div>
            <p className="text-xs text-slate-400">
              Categorizes intent, urgency, and cancer staging requirements.
            </p>
          </div>

          <div className="p-4 rounded-xl border border-slate-800 bg-slate-950/60">
            <div className="text-xs font-bold text-blue-400 mb-1 flex items-center space-x-1.5">
              <ShieldCheck className="w-4 h-4" />
              <span>Verification Agent</span>
            </div>
            <p className="text-xs text-slate-400">
              Cross-verifies drug dosages against published NCCN/FIGO guidelines.
            </p>
          </div>

          <div className="p-4 rounded-xl border border-slate-800 bg-slate-950/60">
            <div className="text-xs font-bold text-emerald-400 mb-1 flex items-center space-x-1.5">
              <GitMerge className="w-4 h-4" />
              <span>Consensus Critic</span>
            </div>
            <p className="text-xs text-slate-400">
              Synthesizes peer agent opinions and filters any residual hallucination.
            </p>
          </div>
        </div>

      </div>
    </div>
  );
}

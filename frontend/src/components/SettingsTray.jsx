import React, { useState } from 'react';
import { X, Sliders, Cpu, Brain, Flame, Key, CheckCircle2, Save } from 'lucide-react';
import { updateAppConfig } from '../api/client';

export default function SettingsTray({
  isOpen,
  onClose,
  settings,
  onUpdateSettings,
  onConfigSaved
}) {
  const [apiKeyInput, setApiKeyInput] = useState('');
  const [savingKey, setSavingKey] = useState(false);
  const [keySaveMessage, setKeySaveMessage] = useState(null);

  if (!isOpen) return null;

  const handleSaveApiKey = async (e) => {
    e.preventDefault();
    if (!apiKeyInput.trim()) return;

    setSavingKey(true);
    setKeySaveMessage(null);
    try {
      await updateAppConfig({ gemini_api_key: apiKeyInput.trim() });
      setKeySaveMessage({ type: 'success', text: 'Saved to config.json!' });
      setApiKeyInput('');
      if (onConfigSaved) onConfigSaved();
    } catch (err) {
      setKeySaveMessage({ type: 'error', text: err.message });
    } finally {
      setSavingKey(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex justify-end bg-slate-950/60 backdrop-blur-sm transition-opacity">
      <div className="w-full max-w-md bg-slate-900 border-l border-slate-800 p-6 shadow-2xl flex flex-col h-full overflow-y-auto">
        
        {/* Header */}
        <div className="flex items-center justify-between pb-4 border-b border-slate-800">
          <div className="flex items-center space-x-2">
            <Sliders className="w-5 h-5 text-blue-400" />
            <h2 className="text-base font-semibold text-white">Pipeline & Engine Settings</h2>
          </div>
          <button
            onClick={onClose}
            className="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 transition"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="space-y-6 py-6 flex-1">
          
          {/* 1. Retrieval Engine Mode */}
          <div>
            <label className="text-xs font-semibold text-slate-300 uppercase tracking-wider block mb-2 flex items-center space-x-1.5">
              <Brain className="w-4 h-4 text-purple-400" />
              <span>Retrieval Architecture Mode</span>
            </label>
            <div className="grid grid-cols-1 gap-2.5">
              <button
                type="button"
                onClick={() => onUpdateSettings({ retrievalMode: 'rl' })}
                className={`p-3 rounded-xl border text-left transition-all ${
                  settings.retrievalMode === 'rl'
                    ? 'border-emerald-500 bg-emerald-500/10 text-white'
                    : 'border-slate-800 bg-slate-950/50 text-slate-400 hover:border-slate-700'
                }`}
              >
                <div className="flex items-center justify-between">
                  <span className="font-semibold text-sm text-emerald-400">🔬 RL Query Rewriter (RRR + PPO)</span>
                  {settings.retrievalMode === 'rl' && <CheckCircle2 className="w-4 h-4 text-emerald-400" />}
                </div>
                <p className="text-xs text-slate-400 mt-1">
                  Flan-T5 seq2seq reformulation + Medical Fidelity Guard + Dual-Query Reciprocal Rank Fusion (RRF).
                </p>
              </button>

              <button
                type="button"
                onClick={() => onUpdateSettings({ retrievalMode: 'laqa' })}
                className={`p-3 rounded-xl border text-left transition-all ${
                  settings.retrievalMode === 'laqa'
                    ? 'border-blue-500 bg-blue-500/10 text-white'
                    : 'border-slate-800 bg-slate-950/50 text-slate-400 hover:border-slate-700'
                }`}
              >
                <div className="flex items-center justify-between">
                  <span className="font-semibold text-sm text-blue-400">⚡ Standard LAQA Rule Analyzer</span>
                  {settings.retrievalMode === 'laqa' && <CheckCircle2 className="w-4 h-4 text-blue-400" />}
                </div>
                <p className="text-xs text-slate-400 mt-1">
                  Rule-based clinical entity extraction, ontology normalization, and ChromaDB partition metadata filter.
                </p>
              </button>
            </div>
          </div>

          {/* 2. Top-K Chunks Slider */}
          <div>
            <div className="flex items-center justify-between mb-2">
              <label className="text-xs font-semibold text-slate-300 uppercase tracking-wider flex items-center space-x-1.5">
                <Cpu className="w-4 h-4 text-blue-400" />
                <span>Evidence Chunks to Retrieve (K)</span>
              </label>
              <span className="px-2 py-0.5 rounded bg-blue-500/20 text-blue-300 text-xs font-mono font-bold">
                K = {settings.k}
              </span>
            </div>
            <input
              type="range"
              min="1"
              max="10"
              step="1"
              value={settings.k}
              onChange={(e) => onUpdateSettings({ k: parseInt(e.target.value) })}
              className="w-full accent-blue-500 bg-slate-800 rounded-lg cursor-pointer h-2"
            />
            <div className="flex justify-between text-[10px] text-slate-500 mt-1">
              <span>1 chunk</span>
              <span>Default (5)</span>
              <span>10 chunks</span>
            </div>
          </div>

          {/* 3. Temperature Slider */}
          <div>
            <div className="flex items-center justify-between mb-2">
              <label className="text-xs font-semibold text-slate-300 uppercase tracking-wider flex items-center space-x-1.5">
                <Flame className="w-4 h-4 text-amber-400" />
                <span>LLM Temperature</span>
              </label>
              <span className="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold">
                {settings.temperature.toFixed(2)}
              </span>
            </div>
            <input
              type="range"
              min="0.0"
              max="1.0"
              step="0.05"
              value={settings.temperature}
              onChange={(e) => onUpdateSettings({ temperature: parseFloat(e.target.value) })}
              className="w-full accent-amber-500 bg-slate-800 rounded-lg cursor-pointer h-2"
            />
            <div className="flex justify-between text-[10px] text-slate-500 mt-1">
              <span>0.0 (Deterministic)</span>
              <span>0.2 (Clinical Default)</span>
              <span>1.0 (Creative)</span>
            </div>
          </div>

          {/* 4. LLM Provider Selector */}
          <div>
            <label className="text-xs font-semibold text-slate-300 uppercase tracking-wider block mb-2 flex items-center space-x-1.5">
              <Cpu className="w-4 h-4 text-indigo-400" />
              <span>Grounded Reader LLM Backend</span>
            </label>
            <select
              value={settings.llmProvider}
              onChange={(e) => onUpdateSettings({ llmProvider: e.target.value })}
              className="w-full bg-slate-950 border border-slate-800 rounded-xl px-3 py-2 text-sm text-slate-200 focus:outline-none focus:border-blue-500"
            >
              <option value="gemini">Google Gemini (gemini-1.5-flash) [Active]</option>
              <option value="openai" disabled>OpenAI (GPT-4o Mini) [Future Extension]</option>
              <option value="claude" disabled>Anthropic (Claude 3.5 Haiku) [Future Extension]</option>
            </select>
            <p className="text-[11px] text-slate-500 mt-1.5">
              Architected with pluggable providers; default configured to Gemini.
            </p>
          </div>

          {/* 5. Gemini API Key Config */}
          <div className="p-4 rounded-xl border border-slate-800 bg-slate-950/70">
            <label className="text-xs font-semibold text-slate-200 flex items-center space-x-1.5 mb-2">
              <Key className="w-4 h-4 text-cyan-400" />
              <span>Gemini API Key Configuration</span>
            </label>
            <p className="text-[11px] text-slate-400 mb-3">
              Stored directly in <code className="text-cyan-300 font-mono">config.json</code>. You can paste it here or edit the file manually.
            </p>

            <form onSubmit={handleSaveApiKey} className="space-y-2">
              <input
                type="password"
                placeholder={settings.hasApiKey ? "Key configured in config.json (paste to replace)" : "Enter Gemini API Key..."}
                value={apiKeyInput}
                onChange={(e) => setApiKeyInput(e.target.value)}
                className="w-full bg-slate-900 border border-slate-700/80 rounded-lg px-3 py-2 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-blue-500 font-mono"
              />
              <button
                type="submit"
                disabled={savingKey || !apiKeyInput.trim()}
                className="w-full py-2 px-3 rounded-lg bg-blue-600 hover:bg-blue-500 disabled:bg-slate-800 disabled:text-slate-600 text-xs font-semibold text-white flex items-center justify-center space-x-1.5 transition"
              >
                <Save className="w-3.5 h-3.5" />
                <span>{savingKey ? 'Saving to config.json...' : 'Save Key to config.json'}</span>
              </button>
            </form>

            {keySaveMessage && (
              <p className={`text-xs mt-2 ${keySaveMessage.type === 'success' ? 'text-emerald-400' : 'text-red-400'}`}>
                {keySaveMessage.text}
              </p>
            )}
          </div>

        </div>

        {/* Footer */}
        <div className="pt-4 border-t border-slate-800 flex justify-end">
          <button
            onClick={onClose}
            className="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-sm font-medium text-white transition"
          >
            Done
          </button>
        </div>

      </div>
    </div>
  );
}

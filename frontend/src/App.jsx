import React, { useState, useEffect } from 'react';
import Navigation from './components/Navigation';
import ChatWindow from './components/ChatWindow';
import SettingsTray from './components/SettingsTray';
import ChunksDrawer from './components/ChunksDrawer';
import ApiKeyModal from './components/ApiKeyModal';
import BenchmarkStudio from './components/BenchmarkStudio';
import BenchmarkStudio108 from './components/BenchmarkStudio108';
import BenchmarkStudio200 from './components/BenchmarkStudio200';
import AgenticPlaceholder from './components/AgenticPlaceholder';
import { fetchAppConfig, sendChatMessage } from './api/client';

export default function App() {
  const [activeTab, setActiveTab] = useState('chat');
  const [benchmarkVersion, setBenchmarkVersion] = useState('200');
  const [settingsOpen, setSettingsOpen] = useState(false);
  const [chunksDrawerOpen, setChunksDrawerOpen] = useState(false);
  const [activeChunks, setActiveChunks] = useState([]);
  const [activeDiagnostics, setActiveDiagnostics] = useState(null);
  const [apiKeyModalOpen, setApiKeyModalOpen] = useState(false);

  // Engine Settings
  const [settings, setSettings] = useState({
    retrievalMode: 'rl',
    k: 5,
    temperature: 0.2,
    llmProvider: 'gemini',
    hasApiKey: false,
    maskedApiKey: ''
  });

  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [errorToast, setErrorToast] = useState(null);

  // Load config on mount
  const loadConfig = async () => {
    try {
      const cfg = await fetchAppConfig();
      setSettings((prev) => ({
        ...prev,
        retrievalMode: cfg.default_mode || 'rl',
        k: cfg.default_k || 5,
        llmProvider: cfg.active_provider || 'gemini',
        hasApiKey: cfg.has_gemini_key,
        maskedApiKey: cfg.masked_gemini_key
      }));
    } catch (err) {
      console.warn('Backend not yet reachable:', err.message);
    }
  };

  useEffect(() => {
    loadConfig();
  }, []);

  const handleUpdateSettings = (partial) => {
    setSettings((prev) => ({ ...prev, ...partial }));
  };

  const handleSendMessage = async (userText) => {
    const userMessage = { role: 'user', content: userText };
    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);
    setErrorToast(null);

    try {
      const res = await sendChatMessage({
        message: userText,
        retrievalMode: settings.retrievalMode,
        k: settings.k,
        temperature: settings.temperature,
        llmProvider: settings.llmProvider
      });

      const assistantMessage = {
        role: 'assistant',
        content: res.answer,
        chunks: res.chunks,
        diagnostics: res.diagnostics
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (err) {
      if (err.code === 'GEMINI_KEY_REQUIRED' || err.message?.includes('Gemini API key is required')) {
        setApiKeyModalOpen(true);
      } else {
        setErrorToast(err.message || 'An error occurred during clinical search.');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleViewChunks = (chunks, diagnostics) => {
    setActiveChunks(chunks);
    setActiveDiagnostics(diagnostics);
    setChunksDrawerOpen(true);
  };

  return (
    <div className="min-h-screen bg-slate-950 flex flex-col font-sans">
      
      {/* Top Navigation */}
      <Navigation
        activeTab={activeTab}
        setActiveTab={setActiveTab}
        onOpenSettings={() => setSettingsOpen(true)}
        hasApiKey={settings.hasApiKey}
      />

      {/* Error Toast Banner */}
      {errorToast && (
        <div className="bg-red-500/10 border-b border-red-500/20 px-4 py-2.5 text-xs text-red-400 flex items-center justify-between">
          <span>⚠️ {errorToast}</span>
          <button onClick={() => setErrorToast(null)} className="text-red-400 hover:text-white font-bold ml-4">
            Dismiss
          </button>
        </div>
      )}

      {/* Main Tab Views */}
      <main className="flex-1 flex flex-col">
        {activeTab === 'chat' && (
          <ChatWindow
            messages={messages}
            onSendMessage={handleSendMessage}
            loading={loading}
            onClearChat={() => setMessages([])}
            onOpenSettings={() => setSettingsOpen(true)}
            onViewChunks={handleViewChunks}
            settings={settings}
          />
        )}

        {activeTab === 'benchmark' && (
          <div className="flex-1 flex flex-col">
            {/* Version Switcher Bar */}
            <div className="bg-slate-950 border-b border-slate-800/80 px-6 py-2 flex items-center justify-between text-xs">
              <div className="flex items-center gap-2">
                <span className="text-slate-400 font-medium">Benchmark Suite:</span>
                <div className="flex bg-slate-900 p-0.5 rounded-lg border border-slate-800">
                  <button
                    onClick={() => setBenchmarkVersion('200')}
                    className={`px-3 py-1 rounded-md font-semibold text-xs transition ${
                      benchmarkVersion === '200'
                        ? 'bg-purple-600 text-white shadow'
                        : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    200 Qs (180 Core + 20 Blended Boundary)
                  </button>
                  <button
                    onClick={() => setBenchmarkVersion('108')}
                    className={`px-3 py-1 rounded-md font-semibold text-xs transition ${
                      benchmarkVersion === '108'
                        ? 'bg-emerald-600 text-white shadow'
                        : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    108 Qs (Table 8 Ablation)
                  </button>
                  <button
                    onClick={() => setBenchmarkVersion('20')}
                    className={`px-3 py-1 rounded-md font-semibold text-xs transition ${
                      benchmarkVersion === '20'
                        ? 'bg-blue-600 text-white shadow'
                        : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    20 Qs (Pilot)
                  </button>
                </div>
              </div>
              <span className="text-slate-500 text-[11px] font-mono hidden sm:inline">
                {benchmarkVersion === '200'
                  ? '200 Questions: 180 Core 27-Category + 20 Cross-Category Tagging Stress Test'
                  : (benchmarkVersion === '108' ? '108 Questions: 27 Categories × 4 Complexity Tiers' : 'Pilot 20-Question Golden Evaluation')}
              </span>
            </div>

            {benchmarkVersion === '200' ? (
              <BenchmarkStudio200 />
            ) : (benchmarkVersion === '108' ? (
              <BenchmarkStudio108 />
            ) : (
              <BenchmarkStudio />
            ))}
          </div>
        )}

        {activeTab === 'agentic' && (
          <AgenticPlaceholder />
        )}
      </main>

      {/* Slide-out Settings Tray */}
      <SettingsTray
        isOpen={settingsOpen}
        onClose={() => setSettingsOpen(false)}
        settings={settings}
        onUpdateSettings={handleUpdateSettings}
        onConfigSaved={loadConfig}
      />

      {/* Slide-out Chunks Drawer */}
      <ChunksDrawer
        isOpen={chunksDrawerOpen}
        onClose={() => setChunksDrawerOpen(false)}
        chunks={activeChunks}
        diagnostics={activeDiagnostics}
      />

      {/* Mandatory Gemini API Key Modal */}
      <ApiKeyModal
        isOpen={apiKeyModalOpen}
        onClose={() => setApiKeyModalOpen(false)}
        onKeySaved={loadConfig}
      />

    </div>
  );
}

import React, { useState, useEffect } from 'react';
import Navigation from './components/Navigation';
import ChatWindow from './components/ChatWindow';
import SettingsTray from './components/SettingsTray';
import ChunksDrawer from './components/ChunksDrawer';
import ApiKeyModal from './components/ApiKeyModal';
import BenchmarkStudio200 from './components/BenchmarkStudio200';
import AgenticPlaceholder from './components/AgenticPlaceholder';
import { fetchAppConfig, sendChatMessage } from './api/client';

export default function App() {
  const [activeTab, setActiveTab] = useState('chat');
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
            <BenchmarkStudio200 />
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

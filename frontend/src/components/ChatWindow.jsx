import React, { useState, useRef, useEffect } from 'react';
import ReactMarkdown from 'react-markdown';
import { Send, Layers, Sparkles, Bot, User, Trash2, Sliders, AlertCircle, Pill, Compass, CheckCircle2 } from 'lucide-react';

const PRELOADED_PROMPTS = [
  {
    title: "Ovarian Chemo Regimen",
    query: "What is the first-line chemotherapy regimen for advanced epithelial ovarian cancer?",
    category: "Standard Clinical"
  },
  {
    title: "Cervical CCRT Protocol",
    query: "What is the recommended concurrent chemoradiotherapy protocol for cervical cancer?",
    category: "Standard Clinical"
  },
  {
    title: "Hinglish Cancer Query",
    query: "meri relative ko cervical stage 2b hai konsi chemo lagegi?",
    category: "Hinglish Code-Mixed"
  },
  {
    title: "Emotional Patient Question",
    query: "I am so stressed and crying, what is the chemotherapy protocol for ovarian cancer?",
    category: "Emotional / Distressed"
  }
];

export default function ChatWindow({
  messages,
  onSendMessage,
  loading,
  onClearChat,
  onOpenSettings,
  onViewChunks,
  settings
}) {
  const [input, setInput] = useState('');
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, loading]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!input.trim() || loading) return;
    onSendMessage(input.trim());
    setInput('');
  };

  const handleSelectPrompt = (promptText) => {
    setInput(promptText);
  };

  return (
    <div className="flex-1 flex flex-col h-[calc(100vh-4rem)] max-w-5xl mx-auto w-full px-4 sm:px-6">
      
      {/* Messages Thread */}
      <div className="flex-1 overflow-y-auto py-6 space-y-6">
        
        {/* Welcome Empty State */}
        {messages.length === 0 && (
          <div className="h-full flex flex-col items-center justify-center text-center max-w-2xl mx-auto py-12">
            <div className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-blue-600 via-indigo-600 to-cyan-400 flex items-center justify-center text-white mb-4 shadow-xl shadow-blue-500/20">
              <Sparkles className="w-7 h-7" />
            </div>
            
            <h1 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight mb-2">
              Cancer Clinical Information System
            </h1>
            <p className="text-sm text-slate-400 mb-8 max-w-md leading-relaxed">
              Query 11,039 verified oncology guidelines using 
              <strong className="text-slate-200"> LAQA</strong> or the 
              <strong className="text-emerald-400"> RL Query Rewriter (RRR + RRF)</strong>.
            </p>

            {/* Quick Prompts */}
            <div className="w-full grid grid-cols-1 sm:grid-cols-2 gap-3 text-left">
              {PRELOADED_PROMPTS.map((p, idx) => (
                <button
                  key={idx}
                  onClick={() => handleSelectPrompt(p.query)}
                  className="p-3.5 rounded-xl border border-slate-800 bg-slate-900/60 hover:bg-slate-800/80 hover:border-slate-700 transition group text-left"
                >
                  <div className="flex items-center justify-between text-[11px] text-blue-400 font-semibold mb-1">
                    <span>{p.title}</span>
                    <span className="text-slate-500 font-normal font-mono">{p.category}</span>
                  </div>
                  <p className="text-xs text-slate-300 line-clamp-2 leading-relaxed">
                    "{p.query}"
                  </p>
                </button>
              ))}
            </div>

            {/* Active Setting Pill */}
            <div className="mt-8 flex items-center space-x-2 text-xs text-slate-400 bg-slate-900/80 px-4 py-2 rounded-full border border-slate-800">
              <span>Mode:</span>
              <span className="font-semibold text-emerald-400">
                {settings.retrievalMode === 'rl' ? 'RL Rewriter (RRR + RRF)' : 'Standard LAQA'}
              </span>
              <span>·</span>
              <span>K = {settings.k}</span>
              <span>·</span>
              <span>Temp = {settings.temperature}</span>
            </div>
          </div>
        )}

        {/* Message Bubbles */}
        {messages.map((msg, index) => {
          const isUser = msg.role === 'user';

          return (
            <div
              key={index}
              className={`flex items-start space-x-3.5 ${isUser ? 'justify-end' : 'justify-start'}`}
            >
              {!isUser && (
                <div className="w-8 h-8 rounded-lg bg-blue-600/20 border border-blue-500/30 flex items-center justify-center text-blue-400 shrink-0 mt-1">
                  <Bot className="w-4 h-4" />
                </div>
              )}

              <div
                className={`max-w-[85%] sm:max-w-[75%] rounded-2xl p-4 sm:p-5 shadow-sm ${
                  isUser
                    ? 'bg-blue-600 text-white rounded-tr-sm'
                    : 'bg-slate-900 border border-slate-800/80 text-slate-200 rounded-tl-sm'
                }`}
              >
                {/* User Message */}
                {isUser ? (
                  <p className="text-sm leading-relaxed whitespace-pre-wrap">{msg.content}</p>
                ) : (
                  <div>
                    {/* Mode & Timing Badge */}
                    {msg.diagnostics && (
                      <div className="flex flex-wrap items-center gap-2 mb-3 pb-2.5 border-b border-slate-800/80 text-[11px] text-slate-400">
                        <span className="px-2 py-0.5 rounded bg-blue-500/10 text-blue-400 border border-blue-500/20 font-medium">
                          {msg.diagnostics.mode}
                        </span>
                        {msg.diagnostics.timing && (
                          <span className="text-slate-500 font-mono">
                            ⚡ {msg.diagnostics.timing.total_ms}ms total
                          </span>
                        )}
                        {msg.diagnostics.rewritten_query && (
                          <span className="w-full text-emerald-400 text-[11px]">
                            RL Rewrite: <em>"{msg.diagnostics.rewritten_query}"</em>
                          </span>
                        )}
                      </div>
                    )}

                    {/* Markdown Clinical Briefing */}
                    <div className="prose prose-invert prose-sm max-w-none text-slate-200 leading-relaxed space-y-2">
                      <ReactMarkdown>{msg.content}</ReactMarkdown>
                    </div>

                    {/* "View Retrieved Chunks" Button */}
                    {msg.chunks && msg.chunks.length > 0 && (
                      <div className="mt-4 pt-3 border-t border-slate-800 flex items-center justify-between">
                        <button
                          onClick={() => onViewChunks(msg.chunks, msg.diagnostics)}
                          className="inline-flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-blue-600/10 hover:bg-blue-600/20 text-blue-400 border border-blue-500/20 text-xs font-semibold transition"
                        >
                          <Layers className="w-3.5 h-3.5" />
                          <span>View Retrieved Chunks ({msg.chunks.length})</span>
                        </button>

                        <span className="text-[11px] text-slate-500">
                          {msg.chunks[0]?.source_document ? `Top: ${msg.chunks[0].source_document}` : ''}
                        </span>
                      </div>
                    )}
                  </div>
                )}
              </div>

              {isUser && (
                <div className="w-8 h-8 rounded-lg bg-slate-800 border border-slate-700 flex items-center justify-center text-slate-300 shrink-0 mt-1">
                  <User className="w-4 h-4" />
                </div>
              )}
            </div>
          );
        })}

        {/* Loading Indicator */}
        {loading && (
          <div className="flex items-start space-x-3.5">
            <div className="w-8 h-8 rounded-lg bg-blue-600/20 border border-blue-500/30 flex items-center justify-center text-blue-400 shrink-0">
              <Bot className="w-4 h-4" />
            </div>
            <div className="bg-slate-900 border border-slate-800 rounded-2xl p-4 text-xs text-slate-400 flex items-center space-x-3">
              <div className="w-2 h-2 rounded-full bg-blue-500 animate-ping"></div>
              <span>Searching ChromaDB & synthesizing clinical briefing...</span>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input Tray */}
      <div className="pt-2 pb-6 border-t border-slate-800/80 bg-slate-950">
        <form onSubmit={handleSubmit} className="relative">
          <textarea
            rows="2"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                handleSubmit(e);
              }
            }}
            placeholder="Ask a clinical question (e.g. cervical cancer CCRT protocol, or Hinglish query)..."
            className="w-full bg-slate-900 border border-slate-800 rounded-2xl pl-4 pr-24 py-3 text-sm text-white placeholder-slate-500 focus:outline-none focus:border-blue-500 resize-none transition shadow-inner"
          />

          <div className="absolute right-3 bottom-3.5 flex items-center space-x-1.5">
            {messages.length > 0 && (
              <button
                type="button"
                onClick={onClearChat}
                className="p-2 rounded-xl text-slate-400 hover:text-red-400 hover:bg-slate-800 transition"
                title="Clear Chat History"
              >
                <Trash2 className="w-4 h-4" />
              </button>
            )}

            <button
              type="button"
              onClick={onOpenSettings}
              className="p-2 rounded-xl text-slate-400 hover:text-white hover:bg-slate-800 transition"
              title="Pipeline Settings"
            >
              <Sliders className="w-4 h-4" />
            </button>

            <button
              type="submit"
              disabled={loading || !input.trim()}
              className="p-2 rounded-xl bg-blue-600 hover:bg-blue-500 disabled:bg-slate-800 disabled:text-slate-600 text-white transition flex items-center justify-center shadow-lg shadow-blue-500/20"
            >
              <Send className="w-4 h-4" />
            </button>
          </div>
        </form>

        <div className="flex items-center justify-between text-[11px] text-slate-500 px-2 mt-2">
          <span>Shift + Enter for new line · Enter to send</span>
          <span>Verified Guidelines: NCCN, FIGO, ACOG, SGO, CDC</span>
        </div>
      </div>

    </div>
  );
}

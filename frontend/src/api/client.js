/**
 * API Client communicating with the FastAPI backend
 */

export async function fetchAppConfig() {
  const resp = await fetch('/api/config');
  if (!resp.ok) {
    throw new Error(`Failed to load config: ${resp.statusText}`);
  }
  return resp.json();
}

export async function updateAppConfig(payload) {
  const resp = await fetch('/api/config', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  if (!resp.ok) {
    throw new Error(`Failed to update config: ${resp.statusText}`);
  }
  return resp.json();
}

export async function sendChatMessage({
  message,
  retrievalMode = 'rl',
  k = 5,
  temperature = 0.2,
  llmProvider = 'gemini',
  apiKeyOverride = null
}) {
  const resp = await fetch('/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      message,
      retrieval_mode: retrievalMode,
      k,
      temperature,
      llm_provider: llmProvider,
      api_key_override: apiKeyOverride
    })
  });

  const data = await resp.json();

  if (!resp.ok) {
    // If structured error from FastAPI
    if (data.detail && typeof data.detail === 'object') {
      const err = new Error(data.detail.message || 'Error executing request');
      err.code = data.detail.code;
      err.detail = data.detail;
      throw err;
    }
    throw new Error(data.detail || `Server returned ${resp.status}`);
  }

  return data;
}

export async function fetchBenchmarkData() {
  const resp = await fetch('/api/benchmark');
  if (!resp.ok) {
    throw new Error(`Failed to load benchmark: ${resp.statusText}`);
  }
  return resp.json();
}

export async function runBenchmark(k = 5) {
  const resp = await fetch('/api/benchmark/run', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ k })
  });
  if (!resp.ok) {
    const err = await resp.json().catch(() => ({}));
    throw new Error(err.detail || `Benchmark run failed with status ${resp.status}`);
  }
  return resp.json();
}

export function getBenchmarkExportUrl() {
  return '/api/benchmark/export';
}

export async function fetchBenchmark108Data() {
  const resp = await fetch('/api/benchmark/108');
  if (!resp.ok) {
    throw new Error(`Failed to load 108 benchmark: ${resp.statusText}`);
  }
  return resp.json();
}

export async function runBenchmark108(k = 5) {
  const resp = await fetch('/api/benchmark/108/run', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ k })
  });
  if (!resp.ok) {
    const err = await resp.json().catch(() => ({}));
    throw new Error(err.detail || `108 Benchmark run failed with status ${resp.status}`);
  }
  return resp.json();
}

export function getBenchmark108ExportUrl() {
  return '/api/benchmark/108/export';
}

export async function fetchBenchmark200Data() {
  const resp = await fetch('/api/benchmark/200');
  if (!resp.ok) {
    throw new Error(`Failed to load 200 benchmark: ${resp.statusText}`);
  }
  return resp.json();
}

export async function runBenchmark200(k = 5) {
  const resp = await fetch('/api/benchmark/200/run', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ k })
  });
  if (!resp.ok) {
    const err = await resp.json().catch(() => ({}));
    throw new Error(err.detail || `200 Benchmark run failed with status ${resp.status}`);
  }
  return resp.json();
}

export function getBenchmark200ExportUrl() {
  return '/api/benchmark/200/export';
}

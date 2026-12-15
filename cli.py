"""
CLI Entrypoint — Gynecological Oncology RAG System (RL Vanilla + Agent Pipeline).

Usage:
  python cli.py                                  # Interactive chat (RL Vanilla + Gemini)
  python cli.py -q "What is FIGO stage IB1?"     # Single query
  python cli.py -q "..." --agent 1               # 1-Agent Monolithic (Ollama)
  python cli.py -q "..." --agent 11              # 11-Agent Specialist (Ollama)
  python cli.py -q "..." --retrieve-only         # Rewrite + RRF retrieval only
"""

import os
import sys
import argparse

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
AGENT_PIPELINE_DIR = os.path.join(ROOT_DIR, "Pipeline", "Agent pipeline")
for p in (ROOT_DIR, AGENT_PIPELINE_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

from Pipeline.rewriting.inference import ClinicalQueryRewriter
from Pipeline.retrieval.retriever import ClinicalRetriever
from Pipeline.retrieval.rrf_fusion import DualQueryRRFRetriever
from Pipeline.llm import LLMFactory, MissingAPIKeyError


def run_query(
    query: str,
    rewriter: ClinicalQueryRewriter,
    rrf_retriever: DualQueryRRFRetriever,
    agent_mode: str = "llm",
    ollama_model: str = "llama3.2:3b",
    top_k: int = 5,
    retrieve_only: bool = False,
) -> None:
    rl_res = rewriter.rewrite(query)
    rrf_res = rrf_retriever.retrieve_fused(query, rl_res.effective_query, top_k=top_k)

    print("\n" + "=" * 72)
    print(f"Query          : {query}")
    print(f"Rewritten      : {rl_res.rewritten_query} (fallback={rl_res.fallback_triggered})")
    print(f"Retrieved      : {len(rrf_res.chunks)} chunks in {rrf_res.latency_ms:.1f} ms")
    for idx, c in enumerate(rrf_res.chunks, 1):
        print(f"  [{idx}] {c.chunk_id} | sim={c.similarity_score:.3f} | {c.source_reference}")

    if retrieve_only:
        print("=" * 72)
        return

    if agent_mode in ("1", "11"):
        from topology_agents import (
            OllamaChatClient,
            MonolithicSingleAgent,
            ElevenSpecialistAgents,
            format_evidence_for_prompt,
        )

        client = OllamaChatClient(model=ollama_model)
        evidence_list = [c.to_dict() for c in rrf_res.chunks]
        evidence_text = format_evidence_for_prompt(evidence_list)
        agent = (
            MonolithicSingleAgent(client)
            if agent_mode == "1"
            else ElevenSpecialistAgents(client)
        )
        res = agent.run(query, evidence_text)
        print(f"\n--- Agent ({res.topology}) | {res.latency_ms:.0f} ms ---")
        print(res.answer)
    else:
        try:
            llm = LLMFactory.get_provider(provider_name="gemini")
            answer = llm.generate_response(query, rrf_res.chunks)
            print("\n--- Clinical Answer (Gemini) ---")
            print(answer)
        except MissingAPIKeyError:
            print("\n[!] Gemini API key not set in config.json. Use --retrieve-only or --agent 1|11.")

    print("=" * 72)


def main() -> None:
    parser = argparse.ArgumentParser(description="Oncology RAG CLI (RL Vanilla)")
    parser.add_argument("-q", "--query", type=str, help="Single clinical query to run")
    parser.add_argument("-k", "--top-k", type=int, default=5, help="Number of chunks to retrieve")
    parser.add_argument("--agent", choices=["llm", "1", "11"], default="llm", help="Synthesis backend")
    parser.add_argument("--ollama-model", default="llama3.2:3b", help="Ollama model for agent 1 or 11")
    parser.add_argument("--retrieve-only", action="store_true", help="Skip answer synthesis")
    args = parser.parse_args()

    rewriter = ClinicalQueryRewriter()
    retriever = ClinicalRetriever()
    rrf_retriever = DualQueryRRFRetriever(base_retriever=retriever)

    if args.query:
        run_query(
            args.query,
            rewriter,
            rrf_retriever,
            agent_mode=args.agent,
            ollama_model=args.ollama_model,
            top_k=args.top_k,
            retrieve_only=args.retrieve_only,
        )
        return

    print("Oncology RAG CLI (RL Vanilla). Type 'exit' or 'quit' to stop.")
    while True:
        try:
            q = input("\nQuery> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not q or q.lower() in {"exit", "quit"}:
            break
        run_query(
            q,
            rewriter,
            rrf_retriever,
            agent_mode=args.agent,
            ollama_model=args.ollama_model,
            top_k=args.top_k,
            retrieve_only=args.retrieve_only,
        )


if __name__ == "__main__":
    main()

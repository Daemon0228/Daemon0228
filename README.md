<div align="center">

# Daemon

**AI Agent Runtime · Context & Prompt Cache Engineering · Applied LLM Systems**

<p>
  <a href="README_ZH.md">简体中文</a> ·
  <a href="#selected-engineering-benchmarks">Benchmarks</a> ·
  <a href="#featured-projects">Projects</a> ·
  <a href="#technical-focus">Stack</a>
</p>

<p>
  <img src="https://img.shields.io/badge/Focus-AI_Agent_Runtime_%26_Harness-0f172a?style=flat-square" alt="Focus" />
  <img src="https://img.shields.io/badge/Stack-Python_%7C_FastAPI_%7C_LangGraph_%7C_Docker-1d4ed8?style=flat-square" alt="Stack" />
  <img src="https://img.shields.io/badge/Infra-Event_Sourcing_%7C_Sandbox_%7C_RAG-0f766e?style=flat-square" alt="Infra" />
</p>

</div>

---

### Focus

```console
daemon@github:~$ cat focus.txt
ai agent runtimes · context & prompt cache · multi-hop rag · deterministic evaluation
```

Building **reliable, observable, and cost-aware AI Agent runtimes and LLM developer tools** — focused on read/write tool barriers, Prompt Cache prefix preservation, context offloading/compaction boundaries, Human-in-the-Loop checkpointing, sandboxed execution, and statistically grounded evaluation.

---

### Selected Engineering Benchmarks

- **Prompt Cache vs. Context Compaction** ([`coding-agent-harness`](https://github.com/Daemon0228/coding-agent-harness#key-engineering-findings-350-runs-paired-bootstrap-95-ci)) — Across **350+ runs** with paired bootstrap 95% CI, premature compaction cuts peak context 36–42% but raises cost **2.1–3.7×**; disk artifact offloading + cooldown hysteresis eliminates compaction thrashing (**25 → 0**) and cuts LLM summary calls by **78%**.
- **Multi-Hop Agentic RAG & GraphRAG Ablation** ([`agentic-rag`](https://github.com/Daemon0228/agentic-rag#benchmark--ablation-results-hotpotqa-200-questions--66k-passages)) — On HotpotQA (200 questions, ~66k passages), hybrid retrieval + LangGraph sufficiency-checked multi-hop orchestration raises **Recall@5** from `0.785 → 0.915`, **F1** from `0.624 → 0.731`, and RAGAS faithfulness `0.732 → 0.795`; GraphRAG ablation was rationally rejected (`+0.002` F1 n.s. at `+48%` latency).
- **Production Agent Runtime Architecture** ([`agent-forge-platform`](https://github.com/Daemon0228/agent-forge-platform#system-architecture)) — Multi-tenant FastAPI + React/TS workbench unifying Event Sourcing (`Last-Event-ID` SSE resume), `version` optimistic locking, Redis sliding-window rate limits & idempotency, HITL `WAITING_APPROVAL` checkpoints, and hardened Docker/Process dual sandboxes.

---

### Featured Projects

#### Agent Runtime, Harness & RAG

| Project | Highlights | Stack |
| :--- | :--- | :--- |
| [**coding-agent-harness**](https://github.com/Daemon0228/coding-agent-harness) | Framework-free Claude Code–style CLI harness: read concurrency + write barrier, hand-written stdio JSON-RPC MCP, 3-tier process sandbox, switchable context strategies (`spill` / `spill_append`), and 30 base + 10 >1MB-log eval harness. | `Python` `Pydantic` `MCP` `Bootstrap Eval` |
| [**agent-forge-platform**](https://github.com/Daemon0228/agent-forge-platform) | Multi-tenant AI Agent platform with Event Sourcing SSE resume, optimistic locking, Redis coordination, HITL approval pause/resume, Prompt Cache offloading, dual sandboxes, Nginx SSE proxy, and load-test suite. | `Python` `FastAPI` `PostgreSQL` `Redis` `Docker` `React` `TS` |
| [**agentic-rag**](https://github.com/Daemon0228/agentic-rag) | Multi-hop QA system combining hand-written BM25 + BGE dense RRF + cross-encoder reranking, LangGraph query decomposition & evidence-gap retry loop, FastAPI SSE streaming, and Langfuse tracing. | `Python` `LangGraph` `FastAPI` `BM25/BGE` `Langfuse` |
| [**tricouncil-desktop**](https://github.com/Daemon0228/tricouncil-desktop) | Anti-anchoring 3-round council desktop app orchestrating **Claude Code**, **OpenAI Codex**, and **Antigravity** (blind proposals → red-team cross-review → verified judge verdict) with optional Git Worktree isolation. | `Python` `FastAPI` `SSE` `Git Worktree` `CLI/API` |

#### LLM Developer Tooling & Multi-Agent

| Project | Highlights | Stack |
| :--- | :--- | :--- |
| [**feed2llm**](https://github.com/Daemon0228/feed2llm) | Unified multimodal-to-Markdown ingestion CLI: Bilibili/Douyin/Kuaishou/Xiaohongshu/Zhihu/WeChat/YouTube + QQ/WeChat/Douyin chat exports, subtitle-first with GPU `faster-whisper` ASR fallback and clipboard watching. | `Python` `faster-whisper` `yt-dlp` `CUDA` `pytest` |
| [**Ghost_Debate_Engine**](https://github.com/Daemon0228/Ghost_Debate_Engine) | Stateful multi-agent philosophical debate CLI built on LangGraph (`TypedDict` state graph, turn routing, shared transcript memory, and termination guards). | `Python` `LangGraph` `OpenAI-Compatible API` |
| [**ParseEngine_Core**](https://github.com/Daemon0228/ParseEngine_Core) | Local Ollama structured-JSON extraction pipeline for long Chinese documents: overlapping chunking, `RobustJsonParser`, deterministic merging, and schema normalization. | `Python` `Ollama` `Pydantic` `LangChain` `pytest` |

#### Backend & On-Device ML

| Project | Highlights | Stack |
| :--- | :--- | :--- |
| [**wms-enterprise-clean**](https://github.com/Daemon0228/wms-enterprise-clean) | High-concurrency inventory deduction benchmark exploring Redisson distributed locks, Sentinel flow control, Undertow, and reproducible JMeter load scenarios. | `Java 17` `Spring Boot 3` `Redisson` `Sentinel` `JMeter` |
| [**FSL_Dog_Project**](https://github.com/Daemon0228/FSL_Dog_Project) · [**DogClassifier**](https://github.com/Daemon0228/DogClassifier) | End-to-end few-shot image classification pipeline from Python training/export to Android on-device mobile inference. | `Python` `Few-Shot ML` `Android` `Java` |

---

### Technical Focus

| Domain | Tools & Engineering Practice |
| :--- | :--- |
| **Agent & RAG Systems** | Agent Loop & Tool Barriers, MCP (Model Context Protocol), Agent Skills, LangGraph, Prompt Cache Optimization, Context Offloading/Compaction, Hybrid Retrieval (BM25 + Dense + RRF + Reranker), Deterministic Evaluation |
| **Backend & Infrastructure** | Python (`asyncio`, Pydantic v2, FastAPI, SSE), SQL (Indexing, Transactions, Analytical Aggregation), Redis (Sliding-Window Rate Limit, Idempotency, Locks), Docker Sandboxing, Nginx, Linux, Git |
| **Observability & Frontend** | OpenTelemetry, Langfuse, TypeScript, React, `pytest`, Load Testing (`k6` / `Locust` / `asyncio`) |
| **AI-Native Tooling** | Claude Code, OpenAI Codex, Cursor, Antigravity — spec-driven execution and multi-agent verification |

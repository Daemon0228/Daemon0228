<div align="center">

# Daemon

**AI Agent 运行时 · 上下文与 Prompt Cache 工程 · 大模型应用系统**

<p>
  <a href="README.md">English</a> ·
  <a href="#代表性工程实测与结论">实测结论</a> ·
  <a href="#精选开源项目">开源项目</a> ·
  <a href="#技术方向与工程栈">技术栈</a>
</p>

<p>
  <img src="https://img.shields.io/badge/Focus-AI_Agent_Runtime_%26_Harness-0f172a?style=flat-square" alt="Focus" />
  <img src="https://img.shields.io/badge/Stack-Python_%7C_FastAPI_%7C_LangGraph_%7C_Docker-1d4ed8?style=flat-square" alt="Stack" />
  <img src="https://img.shields.io/badge/Infra-Event_Sourcing_%7C_Sandbox_%7C_RAG-0f766e?style=flat-square" alt="Infra" />
</p>

</div>

---

### 关注方向

```console
daemon@github:~$ cat focus.txt
ai agent runtimes · context & prompt cache · multi-hop rag · deterministic evaluation
```

专注于构建 **高可靠、可观测、成本可控的 AI Agent 运行时与大模型开发者工具**——围绕读写分离屏障调度、Prompt Cache 前缀保护、大输出落盘与压缩边界、Human-in-the-Loop 审批断点续跑、容器/进程双模沙箱隔离与统计严谨的自动化评测展开工程实践。

---

### 代表性工程实测与结论

- **Prompt Cache 与上下文压缩成本边界**（[`coding-agent-harness`](https://github.com/Daemon0228/coding-agent-harness/blob/main/README_ZH.md)）—— 基于 30 道基础题 + 10 道超 1MB 日志难题完成 **350+ 次运行与配对 bootstrap 检验**：难题集过早压缩虽降峰值 36%–42%，但破坏前缀缓存导致费用反增 **2.1–3.7 倍**；通过大输出落盘预览 + 防抖冷却机制将压缩抖动从 **25 次降至 0**、LLM 摘要调用减少 **78%**。
- **多跳 Agentic RAG 与 GraphRAG 消融**（[`agentic-rag`](https://github.com/Daemon0228/agentic-rag/blob/main/README_ZH.md)）—— 在 HotpotQA 200 题（约 6.6 万段语料）上，手写 BM25 + BGE 向量 RRF 融合 + Reranker + LangGraph 多跳拆解补检将 **Recall@5** 从 `0.785 → 0.915`、**F1** 从 `0.624 → 0.731`、忠实度 `0.732 → 0.795`；GraphRAG 消融仅增 `0.002` F1（不显著）却增约 `48%` 延迟，评估后理性放弃。
- **生产级多租户 Agent 平台底座**（[`agent-forge-platform`](https://github.com/Daemon0228/agent-forge-platform/blob/main/README_ZH.md)）—— 结合 Event Sourcing（SSE `Last-Event-ID` 精准补帧）、`version` 乐观锁、Redis 滑动窗口限流与幂等去重、HITL 高危审批断点续跑与 Docker/Process 双模沙箱。

---

### 精选开源项目

#### Agent 运行时、Harness 与 RAG

| 项目 | 核心亮点 | 技术栈 |
| :--- | :--- | :--- |
| [**coding-agent-harness**](https://github.com/Daemon0228/coding-agent-harness) | 零重框架手写类 Claude Code 命令行 Harness：只读并发 + 写串行屏障、手写 stdio JSON-RPC MCP、三级权限进程沙箱、可切换上下文策略（`spill` / `spill_append`）与 350+ 次自动化评测套件。 | `Python` `Pydantic` `MCP` `Bootstrap Eval` |
| [**agent-forge-platform**](https://github.com/Daemon0228/agent-forge-platform) | 多租户 AI Agent 平台：Event Sourcing 断线补帧、乐观锁、Redis 并发治理、HITL 审批断点续跑、大输出落盘、双模沙箱、Nginx 无缓冲反代与并发压测。 | `Python` `FastAPI` `PostgreSQL` `Redis` `Docker` `React` `TS` |
| [**agentic-rag**](https://github.com/Daemon0228/agentic-rag) | 多跳问答系统：手写 BM25 + BGE 向量 RRF + 精排、LangGraph 问题拆解与证据完备性补检闭环、FastAPI SSE 流式输出与 Langfuse 追踪。 | `Python` `LangGraph` `FastAPI` `BM25/BGE` `Langfuse` |
| [**tricouncil-desktop**](https://github.com/Daemon0228/tricouncil-desktop) | 面向 **Claude Code × OpenAI Codex × Antigravity** 的三轮防锚定圆桌协同桌面端（独立盲写 → 红队互审 → 确定性验证裁决），支持 CLI/API/Mock 三模与 Git Worktree 隔离。 | `Python` `FastAPI` `SSE` `Git Worktree` `CLI/API` |

#### 大模型工具与多智能体编排

| 项目 | 核心亮点 | 技术栈 |
| :--- | :--- | :--- |
| [**feed2llm**](https://github.com/Daemon0228/feed2llm) | 一站式多平台内容转干净 Markdown 语料工具：B站/抖音/快手/小红书/知乎/公众号/YouTube + QQ/微信/抖音聊天记录，字幕优先 + 本地 GPU `faster-whisper` 转写与剪贴板监听。 | `Python` `faster-whisper` `yt-dlp` `CUDA` `pytest` |
| [**Ghost_Debate_Engine**](https://github.com/Daemon0228/Ghost_Debate_Engine) | 基于 LangGraph 的状态机多智能体辩论引擎（`TypedDict` 共享状态图、轮次路由与确定性停止条件）。 | `Python` `LangGraph` `OpenAI 兼容接口` |
| [**ParseEngine_Core**](https://github.com/Daemon0228/ParseEngine_Core) | 基于本地 Ollama 的长中文文本结构化抽取流水线：重叠切分、`RobustJsonParser`、确定性合并与字段归一化。 | `Python` `Ollama` `Pydantic` `LangChain` `pytest` |

#### 高并发后端与端侧机器学习

| 项目 | 核心亮点 | 技术栈 |
| :--- | :--- | :--- |
| [**wms-enterprise-clean**](https://github.com/Daemon0228/wms-enterprise-clean) | 高并发仓储库存扣减压测工程：Redisson 分布式锁、Sentinel 流控降级、Undertow 与 JMeter 压测场景。 | `Java 17` `Spring Boot 3` `Redisson` `Sentinel` `JMeter` |
| [**FSL_Dog_Project**](https://github.com/Daemon0228/FSL_Dog_Project) · [**DogClassifier**](https://github.com/Daemon0228/DogClassifier) | 端到端小样本图像分类实验：从 Python Few-Shot 训练与模型导出到 Android 手机端本地推理闭环。 | `Python` `Few-Shot ML` `Android` `Java` |

---

### 技术方向与工程栈

| 方向 | 核心技术与工程实践 |
| :--- | :--- |
| **Agent 与 RAG 系统** | Agent Loop 与读写屏障调度、MCP、Agent Skill、LangGraph、Prompt Cache 前缀保护、大输出落盘与防抖压缩、混合检索（BM25 + 向量 + RRF + Reranker）、确定性轨迹评测 |
| **后端与基础设施** | Python（`asyncio`、Pydantic v2、FastAPI、SSE）、SQL（索引/事务/聚合分析）、Redis（滑动窗口限流、幂等去重、分布式锁）、Docker 沙箱、Nginx、Linux、Git |
| **可观测与前端** | OpenTelemetry、Langfuse、TypeScript、React、`pytest`、并发压测（`k6` / `Locust` / `asyncio`） |
| **AI 原生工程工具** | Claude Code、OpenAI Codex、Cursor、Antigravity — Spec 驱动开发与多模型交叉验证 |

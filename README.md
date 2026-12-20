# Daemon

I build coding agents, neuro-symbolic planners, and LLM gateways in Python and Java, focusing on inference cost, concurrent billing, scheduling and recovery.

[简体中文](README_ZH.md)

| Project | Where to start |
| --- | --- |
| [**coding-agent-harness**](https://github.com/Daemon0228/coding-agent-harness) | [Parallel reads and ordered writes](https://github.com/Daemon0228/coding-agent-harness/blob/main/harness/agent.py#L76-L102) with configurable context policies |
| [**llm-gateway**](https://github.com/Daemon0228/llm-gateway) | [Sharded quota reservation and rebalancing](https://github.com/Daemon0228/llm-gateway/blob/main/gateway/src/main/java/dev/daemon/gateway/billing/ChargeService.java#L43-L167) to reduce MySQL row lock contention |
| [**hybrid-fashion-agents**](https://github.com/Daemon0228/hybrid-fashion-agents) | [LLM constraint translation + CP-SAT scheduling](https://github.com/Daemon0228/hybrid-fashion-agents/blob/main/fashion_agents/s5_planner/schedule.py#L160-L240), A\* planning & idempotent recovery |
| [**agentic-rag**](https://github.com/Daemon0228/agentic-rag) | [Follow-up searches](https://github.com/Daemon0228/agentic-rag/blob/main/src/agentic_rag/agent/graph.py#L50-L80) guided by earlier evidence |
| [**agent-forge-platform**](https://github.com/Daemon0228/agent-forge-platform) | [Approval checkpoints and event replay](https://github.com/Daemon0228/agent-forge-platform/blob/main/backend/tests/test_platform_e2e.py#L136-L198) in an end-to-end test |
| [**tricouncil-desktop**](https://github.com/Daemon0228/tricouncil-desktop) | [Independent proposals, blind cross-review, and decision-delta synthesis](https://github.com/Daemon0228/tricouncil-desktop/blob/main/app/council.py#L228-L322) by coding agents |
| [**dsh-skills-manager**](https://github.com/Daemon0228/dsh-skills-manager) | [Preserving files](https://github.com/Daemon0228/dsh-skills-manager/blob/main/test/install.test.ts#L223-L269) when both update and rollback fail |
| [**feed2llm**](https://github.com/Daemon0228/feed2llm) | [Concurrent downloads and sequential GPU transcription](https://github.com/Daemon0228/feed2llm/blob/main/feed2llm/cli.py#L176-L202) |

## Harness · Smaller context, higher cost

Across five evaluation batches I recorded **356 runs**. On 10 hard tasks, three compression strategies cut mean peak context by **36–42%** while raising estimated mean cost per task to **2.1–3.7×** the uncompressed baseline.

![Mean cost in CNY and peak tokens per task. Baseline 0.1217 and 29,661. Summarize 0.4480 and 17,145. Spill 0.2925 and 17,909. Spill with append 0.2614 and 18,994.](assets/cost-peak.png)

Mean steps rose from 28.1 to 33.7–38.6. Peak context alone misses the cost of extra calls. [Task data and calculations](benchmarks/harness.md) · [In-repo paired bootstrap verifier](https://github.com/Daemon0228/coding-agent-harness/blob/main/eval/verify_results.py)

## llm-gateway · 16 users sharing one quota account

Concurrent charges queued on a single MySQL row. Splitting the department account into eight shards raised the highest passing load from **20 to 80 requests/s** (and cut row-lock wait from **512.1 to 100.9 ms/bill**) in a local test with a mock upstream, with zero reconciliation diffs. Verified by 138 automated tests (98 real-container Testcontainers ITs covering Outbox + RabbitMQ Batch execution, six Toxiproxy fault scenarios, OTel/Tempo tracing, versioned Redis auth fencing, inbound Anthropic `/v1/messages`, EWMA routing, and supplier cost reconciliation). [Load stages and lock waits](benchmarks/gateway.md) · [Fault injection log](https://github.com/Daemon0228/llm-gateway/blob/main/docs/fault-injection.md) · [S4 upgrade notes](https://github.com/Daemon0228/llm-gateway/blob/main/docs/milestones/S4-tracing-anthropic-ewma-reconcile.md)

## hybrid-fashion-agents · Keep the LLM out of the solver

On 60 synthetic multi-order schedules, CP-SAT proved optimal on **60/60** (p50 **0.04 s**) and cut weighted tardiness by **34.3%** over greedy. Direct LLM scheduling (`deepseek-v4.1-flash`, 9 cases) took **39k–68k tokens** (p50) and **3.7–7.1 min** per case with `6/9–8/9` validity. Having the LLM emit typed constraints for CP-SAT instead cut cost to **1.3k–2.0k tokens** (p50; mean `1.6k–2.0k`) and **4.9–6.4 s** with `37/39` (template) and `15/15` (hard) unfiltered truth satisfaction, backed by 222 offline tests. [Raw eval logs](https://github.com/Daemon0228/hybrid-fashion-agents/tree/main/evals) · [Gap analysis](https://github.com/Daemon0228/hybrid-fashion-agents/blob/main/docs/GAP_ANALYSIS.md)

## Can the tests detect a broken implementation?

For each of [30 base tasks](benchmarks/task-validation.txt), the hidden test failed or could not be collected before the reference patch. Afterward, the hidden test and the full suite passed.

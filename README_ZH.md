# Daemon

我用 Python 和 Java 开发编程 Agent、神经符号规划系统与大模型网关，关注推理成本、并发计费、约束调度与故障恢复。

[English](README.md)

| 项目 | 从这里看实现 |
| --- | --- |
| [**coding-agent-harness**](https://github.com/Daemon0228/coding-agent-harness) | [并发读取、顺序写入](https://github.com/Daemon0228/coding-agent-harness/blob/main/harness/agent.py#L76-L102)，对比上下文压缩策略 |
| [**llm-gateway**](https://github.com/Daemon0228/llm-gateway) | [分片预扣与升序加锁再平衡](https://github.com/Daemon0228/llm-gateway/blob/main/gateway/src/main/java/dev/daemon/gateway/billing/ChargeService.java#L43-L167)，缓解 MySQL 行锁争用 |
| [**hybrid-fashion-agents**](https://github.com/Daemon0228/hybrid-fashion-agents) | [LLM 约束翻译 + CP-SAT 多订单排程](https://github.com/Daemon0228/hybrid-fashion-agents/blob/main/fashion_agents/s5_planner/schedule.py#L160-L240)、A\* 符号规划与幂等断点续跑 |
| [**agentic-rag**](https://github.com/Daemon0228/agentic-rag) | 用第一轮证据[构造下一轮检索](https://github.com/Daemon0228/agentic-rag/blob/main/src/agentic_rag/agent/graph.py#L50-L80) |
| [**agent-forge-platform**](https://github.com/Daemon0228/agent-forge-platform) | [写入审批与断线续传](https://github.com/Daemon0228/agent-forge-platform/blob/main/backend/tests/test_platform_e2e.py#L136-L198)的端到端测试 |
| [**tricouncil-desktop**](https://github.com/Daemon0228/tricouncil-desktop) | 多个 Agent [独立提案、匿名互评与决策变更汇总](https://github.com/Daemon0228/tricouncil-desktop/blob/main/app/council.py#L228-L322) |
| [**dsh-skills-manager**](https://github.com/Daemon0228/dsh-skills-manager) | [更新和回滚都失败](https://github.com/Daemon0228/dsh-skills-manager/blob/main/test/install.test.ts#L223-L269)时保留旧文件 |
| [**feed2llm**](https://github.com/Daemon0228/feed2llm) | [并发下载、串行转写](https://github.com/Daemon0228/feed2llm/blob/main/feed2llm/cli.py#L176-L202)音视频 |

## Harness · 上下文缩短了，为什么更贵？

五批评测共 **356 次运行**。其中 10 道难题各跑 4 种策略。相较于不压缩，三种压缩策略让平均峰值上下文降低 **36%–42%**，每题平均估算费用却升至 **2.1–3.7 倍**。

![10 道难题的平均费用与峰值上下文对比。不压缩为 0.1217 元、29,661 token。摘要为 0.4480 元、17,145 token。落盘为 0.2925 元、17,909 token。落盘加追加为 0.2614 元、18,994 token。](assets/cost-peak-zh.png)

平均步数从 28.1 增至 33.7–38.6。只看单次请求的峰值，会漏掉额外调用的费用。[逐题数据与复算方法](benchmarks/harness-zh.md) · [仓库内配对 Bootstrap 复算脚本](https://github.com/Daemon0228/coding-agent-harness/blob/main/eval/verify_results.py)

## llm-gateway · 16 人共用一个额度账户

并发扣款都在等同一行锁。将部门账户拆成 8 个子账户后，本地模拟上游压测中，完整通过的最高档位从 **20 提升到 80 请求/秒**，每笔账单平均行锁等待从 **512.1 降至 100.9 ms**，两轮对账均无差异。仓库含 138 项自动化测试（98 项真实容器集成测试，覆盖 Outbox + RabbitMQ 批量任务、6 项 Toxiproxy 故障注入、OTel/Tempo 全链路追踪、版本化鉴权缓存、Anthropic `/v1/messages` 入站适配、EWMA 自适应路由与供应商成本对账）。[压测记录与锁等待](benchmarks/gateway-zh.md) · [故障注入实测](https://github.com/Daemon0228/llm-gateway/blob/main/docs/fault-injection.md) · [S4 升级实测](https://github.com/Daemon0228/llm-gateway/blob/main/docs/milestones/S4-tracing-anthropic-ewma-reconcile.md)

## hybrid-fashion-agents · 让 LLM 写约束，把求解交给求解器

在 60 组多订单合成排程上，CP-SAT **60/60 证明最优**（p50 **0.04 s**），加权拖期较贪心降 **34.3%**。让 LLM（`deepseek-v4.1-flash`，9 例）直接排程，每例 p50 需 **3.9–6.8 万 token**、耗时 **3.7–7.1 分钟**，合法率仅 `6/9–8/9`；改为让 LLM 输出类型化约束交给 CP-SAT 求解，消耗降至 p50 **1.3k–2.0k token**（均值 `1.6k–2.0k`）、**4.9–6.4 秒**，未过滤真实规则满足率达 `37/39`（模板集）与 `15/15`（难例集），附 222 项离线测试。[原始评测数据](https://github.com/Daemon0228/hybrid-fashion-agents/tree/main/evals) · [局限与差距审计](https://github.com/Daemon0228/hybrid-fashion-agents/blob/main/docs/GAP_ANALYSIS.md)

## 评测题能检出错误吗？

[30 道基础题](benchmarks/task-validation.txt)逐题校验。应用参考补丁前，隐藏测试失败或无法收集。打上补丁后，隐藏测试和全套测试全部通过。

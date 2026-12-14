# llm-gateway · Contention on a shared quota row

[Profile](../README.md) · [简体中文](gateway-zh.md) · [Repository](https://github.com/Daemon0228/llm-gateway) · [Full S3 report](https://github.com/Daemon0228/llm-gateway/blob/main/docs/milestones/S3-hot-account.md) · [Load stages](rates.csv) · [Audit metrics](audit.csv) · [Verification script](verify.py)

Each of 16 users had a separate key, but every reservation updated the same department row. Splitting the account into eight shards lets a request ID hash select one shard ([ChargeService.java](https://github.com/Daemon0228/llm-gateway/blob/main/gateway/src/main/java/dev/daemon/gateway/billing/ChargeService.java#L43-L167)). If it lacks funds, the transaction rolls back before a new transaction locks accounts in ascending ID order, checks total funds and rebalances. This avoids acquiring extra locks out of order.

| Local k6 test | One row | Eight shards |
| --- | ---: | ---: |
| Highest passing target (req/s) | 20 | 80 |
| Successful / sent at that rate | 401/401 | 1,601/1,601 |
| Observed completions/s at that rate | 19.81 | 78.75 |
| Next target (req/s) | 30 | 120 |
| Dropped iterations at next target | 85 | 440 |
| Row lock wait per settled bill | 512.1 ms | 100.9 ms |
| Account-to-ledger discrepancies | 0 | 0 |

## What the rates mean

Both runs used one department, 16 users, a 200 ms mock upstream and the same MySQL durability settings. Each non-streaming stage lasted 20 seconds. Passing required zero dropped iterations, zero HTTP failures and the scheduled request count within one boundary iteration. All requests at passing stages succeeded.

These are the highest passing targets tested locally. Production capacity remains unmeasured. Lock wait is cumulative InnoDB wait time over the entire run divided by settled bills, including other test stages. Run `python verify.py` in this directory to check the exported metrics. This report includes metric extracts and calculation code only.

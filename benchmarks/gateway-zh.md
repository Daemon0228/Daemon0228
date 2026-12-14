# llm-gateway · 部门账户的行锁争用

[返回主页](../README_ZH.md) · [English](gateway.md) · [项目仓库](https://github.com/Daemon0228/llm-gateway) · [完整 S3 压测报告](https://github.com/Daemon0228/llm-gateway/blob/main/docs/milestones/S3-hot-account.md) · [各档请求](rates.csv) · [对账与行锁](audit.csv) · [复算脚本](verify.py)

同一部门的 16 名用户各持一把 Key。每次预扣都要更新同一行部门额度。把部门账户拆成 8 份后，按请求 ID 哈希选择子账户（[ChargeService.java](https://github.com/Daemon0228/llm-gateway/blob/main/gateway/src/main/java/dev/daemon/gateway/billing/ChargeService.java#L43-L167)）。选中的子账户余额不足时，先回滚释放锁，再按账户 ID 升序加锁，核对部门总额并重新分配。这避免了拿着一部分锁再逆序申请其他锁。

| 本地 k6 压测 | 单账户 | 8 个子账户 |
| --- | ---: | ---: |
| 最高完整通过档位（请求/秒） | 20 | 80 |
| 该档成功 / 发出 | 401/401 | 1,601/1,601 |
| 该档实际完成速率（请求/秒） | 19.81 | 78.75 |
| 下一档目标（请求/秒） | 30 | 120 |
| 下一档丢弃迭代 | 85 | 440 |
| 整轮行锁等待 / 结算账单 | 512.1 ms | 100.9 ms |
| 账户与流水不一致数 | 0 | 0 |

## 如何读这组数字

两轮都使用 1 个部门、16 个用户、200 ms 模拟上游延迟和相同的 MySQL 持久化设置。非流式每档 20 秒。通过档要求没有丢弃迭代、没有 HTTP 失败且发起量符合计划，允许边界多或少 1 次。本次通过档的请求全部成功。

20 和 80 是测过的最高通过档位，无法据此确定生产吞吐上限。行锁指标用整轮 InnoDB 累计等待毫秒数除以结算账单数，包含其他压测阶段。下载本目录执行 `python verify.py` 即可核对。这里只提供压测指标摘录和复算代码。

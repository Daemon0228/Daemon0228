# Harness · Cost and peak context

[Profile](../README.md) · [简体中文](harness-zh.md) · [Run metrics](runs.csv) · [Verification script](verify.py)

The five batches contain 356 distinct batch, task and strategy combinations. The counts are 120 for full, 16 for subforce, 120 for v2, 60 for v3 and 40 for hard2. Only the ten hard2 tasks enter this comparison.

| Strategy | CNY/task | Peak tokens | Steps | Solved |
| --- | ---: | ---: | ---: | ---: |
| baseline | 0.1217 | 29,661 | 28.1 | 8/10 |
| summarize | 0.4480 | 17,145 | 33.7 | 4/10 |
| spill | 0.2925 | 17,909 | 34.8 | 6/10 |
| spill_append | 0.2614 | 18,994 | 38.6 | 6/10 |

Cost, peak tokens and steps are means per task. Rereading lost context could explain some extra steps. These runs do not isolate the effects of rereads, summaries and cache changes. Ten tasks are too few to establish a solve-rate difference.

## Method

The model was deepseek-v4.1-flash with a 40-step cap. Compression triggered at 8,000 tokens and targeted 5,000. Estimated costs include summaries and use experimental prices of 1 CNY per million uncached input tokens, 0.02 for cached input and 4 for output.

The [CSV](runs.csv) preserves record order. Taking the last run per task and strategy from 60 hard2 records yields 40 results and reproduces the [published comparison](https://github.com/Daemon0228/coding-agent-harness/blob/e3ccd01c33d0276cd864cba8bc46ce5835f07cf5/README_ZH.md#L153-L174). Taking the first run instead gives 1.94–3.65× the baseline cost.

Run `python verify.py` in this directory to compute both variants and the gateway metrics offline. [Hard task generator](https://github.com/Daemon0228/coding-agent-harness/blob/e3ccd01c33d0276cd864cba8bc46ce5835f07cf5/eval/tools/build_hard.py)

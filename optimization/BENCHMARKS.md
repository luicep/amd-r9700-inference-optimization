# Historical benchmarks

| Prompt and condition | Requests | Wall time | TTFT (first request) | Output tokens / wall second |
|---|---:|---:|---:|---:|
| 105,481 tokens, cold | 1 | 9.648 s | 7.79 s | 53.07 |
| Same input cached | 1 | 2.079 s | 0.25 s | 246.22 |
| 105,481 tokens, cached 8 requests (run 2) | 8 | 6.603 s | 0.96 s | 620.34 |
| 105,481 tokens, cached 16 requests (run 2) | 16 | 12.404 s | 7.12 s | 660.42 |
| 979,317 tokens, cold | 1 | 117.911 s | 112.65 s | 4.34 |
| Same input, 976,896 cached | 1 | 5.845 s | 0.46 s | 87.60 |

95.04% lower wall time for the near-million input, about 20.17× faster for this matching cached request. The short-prompt separate replay recorded best aggregate 1,591.09 output tokens/s (16 requests). That is not single-user decode speed or a long-context result. Results are historical; quality, physical multi-client load and sustained cooling require separate proof.

[Complete CSV](../demo/benchmark-results.csv) · [Raw sanitized measurements](../evidence/benchmark-dec30.json) · [Cost calculations and assumptions](../evidence/workload-cost-estimates.json)

Run `python3 optimization/tools/summarize.py` from anywhere to recompute selected figures from JSON.

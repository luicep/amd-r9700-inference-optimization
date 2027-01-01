# Troubleshooting and optimization boundaries

| Symptom | Diagnose | Adjust and re-test |
|---|---|---|
| Out of memory | Separate weights, KV cache and activation peaks | Reduce context, concurrent slots or use validated smaller precision/model |
| Slow first token | Compare cold/warm and cached tokens | Reuse stable prefixes; confirm cache residency, do not claim faster decode |
| High tokens/s but slow user experience | Check per-request latency and queue time | Reduce concurrency; compare same workload |
| Second GPU underused | Inspect actual device utilization and link status | Verify supported TP or independent-worker placement |
| Heat or power spikes | Compare board power, junction and edge temperatures | Use vendor-supported defaults and cooling; stop when limits/errors occur |
| Worse answers | Run fixed quality checks | Revert quantization or speculative settings; speed alone is insufficient |

No universal voltage, fan, power or hotspot limit is recommended. Do not export actual host service addresses or open remote inference ports. The retained telemetry is evidence, not a recommendation to reproduce its temperature.

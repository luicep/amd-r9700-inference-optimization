# Multi-GPU LLM Inference Optimization

I tuned and benchmarked local inference on a Fedora workstation using two Radeon AI PRO R9700 GPUs. The goal was to support long-context work and parallel requests without depending on a remote model for every task.

## What I worked on
- Tensor parallelism across two GPUs, quantized inference and an 8-bit KV cache configuration.
- Context scaling, prefix-cache reuse and concurrent requests.
- Collecting power, temperature, VRAM and throughput measurements during benchmark runs.
- Persistent fan-service configuration, rather than relying on manual changes.

## December 30 measurements

| Workload | Observed result |
|---|---:|
| Short prompt, 1 request, best of two | 335.49 tokens/s |
| Short prompt, 16 concurrent, best of two | 1,591.09 aggregate tokens/s |
| 105,481-token prompt, cold / cached | 53.07 / 246.22 tokens/s |
| 979,317-token prompt, cold / cached | 4.34 / 87.60 tokens/s |
| 105k prompt, 16 concurrent, best of two | 660.42 aggregate tokens/s |

Each long-context response generated 512 tokens. These are completion tokens divided by request wall time (or by the shared elapsed window for concurrent requests), not isolated decode rates. The near-million-token repeat reduced wall time from 117.91 to 5.84 seconds; the short and long prompt workloads are not interchangeable. These are custom synthetic benchmarks, not claims of model accuracy, broad hardware superiority or a standardized comparison.

The Dec 31 configuration file records 1,048,576 max model length, tensor parallelism 2, 16 max sequences and i8 KV cache. This is configuration evidence, not runtime readback. The fan service was enabled and active at collection.

[Benchmark groups, request metrics and GPU telemetry summaries](../evidence/benchmark-dec30.json). [Earlier benchmark evidence](../evidence/previous) uses a different workload and is not directly comparable.

## Check the evidence
Run `python3 verify_evidence.py` from this directory. It checks the exported evidence and recalculates measurements, not the original workload. [Actual verifier output](../evidence/verification.txt).

## Investigation progression

The expanded presentation and [evidence index](../evidence/EVIDENCE_INDEX.md) document the intermediate experiments, interpretation, and remaining validation actions. Selected new excerpts are derived from the original private archive and identified by original file hash.

## Native Hermes vs. measured local performance

The archived native framework provides compression, tool-result pruning, deferred tool discovery and cache-aware delegation. The source summary retains SHA-256 fingerprints and an upstream sibling-cache example; it does not establish feature activation or a separately measured speedup on the workstation. Engine caching and the synthetic scheduler tests have separate evidence boundaries. See [native optimization evidence](../evidence/hermes-native-optimization.json).

The [workload cost record](../evidence/workload-cost-estimates.json) compares equivalent nominal token volumes at the owner-selected $0.12/kWh assumption. GPU-only electricity extrapolates recorded power and elapsed time, and API prices assume cache hits; no total ownership or quality equivalence is claimed. The verifier recomputes the estimates from the original benchmark.

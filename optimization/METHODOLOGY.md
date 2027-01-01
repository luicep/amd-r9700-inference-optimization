# Benchmark methodology

1. Choose a neutral prompt with a known token count and cap output at a fixed 512 tokens for historical comparability. Record tokenizer/model and whether the cap was reached; cap-limited results do not establish complete answers.
2. Start with one cold request and measure end-to-end seconds and time to first token (TTFT). Repeat the identical prefix under warm conditions; confirm actual cached token count. Keep output target and decoding settings fixed.
3. Sweep 1, 4, 8 and 16 independent concurrent requests under a stable context budget. Record per-request TTFT, total completion tokens and batch wall time, not the sum of individual rates.
4. Repeat each condition, report median/range. When possible collect prefill tokens/s, decode tokens/s, per-request latency percentiles, VRAM, edge/junction temperature and board power. Do not confuse wall-normalized output rate with decode speed.
5. Check output validity separately using neutral known-answer tasks and structured output validation. Compare quality at the same settings before tuning an optimization.
6. Measure GPU energy as mean board power × elapsed hours; wall energy requires a wall meter. Recompute the historical $0.12/kWh assumption separately from current tariffs or provider prices. No heating claims.
7. Change one dimension at a time, stop at vendor-supported safety limits, and restore the last passing configuration.

Use [recorded CSV and API example](../demo/README.md) and the [offline verifier](../verify_evidence.py); no external request is sent by the summary utility. Public reading: [AMD ROCm profiling](https://rocm.docs.amd.com/), [NVIDIA GenAI-Perf](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/perf_benchmark/genai-perf-README.html). Consult engine-compatible tooling.

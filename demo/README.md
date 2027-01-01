# Benchmarks and local API

[Recorded benchmark CSV](benchmark-results.csv) is derived from the existing Dec 30 receipts; this export does not rerun GPU inference. Each row reports completion tokens divided by group wall time. First-request latency is supplied only when the record contains it; it is not a group percentile. See the [original evidence](../evidence/benchmark-dec30.json).

## Optional API smoke test

If an OpenAI-compatible local service is already running, substitute its verified endpoint and model name. This is a new request if you execute it; no request has been sent by this package.

```sh
curl --fail http://127.0.0.1:8193/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"YOUR_LOCAL_MODEL_ID","messages":[{"role":"user","content":"Explain why a computer fan is important in one sentence."}],"max_tokens":64,"temperature":0}'
```

## Comparable benchmarks

Record engine commit, GPU model/count, driver, exact model and quantization, cache dtype, prompt/output lengths and request concurrency. Run a cold and warm condition separately, repeat each, report median and spread. Capture TTFT (time to first token), output throughput, end-to-end latency, VRAM, temperature and power. Report answer-quality evaluation separately. The historical engine comparison was recorded on a separate host with differing settings, not a controlled comparison to this workstation. See [community methods](../references/COMMUNITY-REFERENCES.md).

Use the existing offline verifier first: `python3 verify_evidence.py`.

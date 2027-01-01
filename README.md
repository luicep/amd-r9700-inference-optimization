# Local AI Infrastructure & Optimization

Built and optimized a local language-model inference service to make large AI models available on a workstation rather than relying on a cloud provider for every request. The system supports long documents and conversations, parallel requests, and workload-specific tuning on two AMD Radeon AI PRO R9700 GPUs.

The engineering focused on fitting models and their working context into GPU memory, distributing computation, reusing previously processed input, and measuring throughput, latency and resource usage. The aim is reusable, hardware-aware guidance for local AI workloads, with greater control over data and execution.

## System at a glance

![Local inference service with context cache, scheduler and dual R9700 GPUs; cold vs cached synthetic input and concurrent throughput](assets/engineering-overview.png)

The inference service uses model quantization (a reduced numerical precision to save memory), distributed GPU computation and context caching. The benchmark guide separates first-token latency, total elapsed time and combined throughput.

The cached result is a matched repeat, not a first-time prompt; aggregate throughput is not single-user generation speed. Synthetic requests do not establish answer quality, physical multi-workstation deployment or sustained cooling.

<details>
<summary>Recorded measurements and benchmark scope</summary>

| Recorded result | Meaning |
|---|---|
| **979,317 tokens** | Largest recorded synthetic input (tokens are units of text processed by the model) |
| **117.91 s → 5.84 s** | Same near-million-token request, cold vs cached |
| **95.04% lower elapsed time** | Near-million-token cache reuse, matching workload |
| **1,591.09 output tokens/s** | Aggregate short-prompt throughput across 16 concurrent requests |

</details>

## Project presentation

<p align="center">
  <a href="presentation/llm-inference-optimization-case-study.pdf"><img src="assets/previews/01-cover.png" width="62%" alt="Open the project case study (PDF)"></a>
</p>

<p align="center"><a href="presentation/llm-inference-optimization-case-study.pdf"><strong>Read the full case study (PDF)</strong></a></p>

## Engineering contributions

| Engineering area | Contribution |
|---|---|
| **Local model deployment** | Model/engine selection, quantization and memory-aware capacity planning. |
| **Multi-GPU inference** | Tensor parallelism, context scaling and concurrent request handling. |
| **Cache optimization** | Matched cold/cached tests, context reuse and resource tuning. |
| **Performance and reliability** | Power, VRAM, temperature and throughput telemetry; persistent fan-service configuration. |
| **Capacity and cost analysis** | Workload-matched benchmarking and explicitly scoped electricity/API estimates. |

## Technical resources

| Purpose | Resources |
|---|---|
| **Reproduce and tune** | [Hardware-adaptive guide](optimization/README.md) · [Benchmarks](optimization/BENCHMARKS.md) · [Test methodology](optimization/METHODOLOGY.md) |
| **Configure and operate** | [Practical configuration](docs/CONFIGURATION.md) · [Configuration reference](optimization/CONFIGURATIONS.md) · [Engineering workflow and QA](docs/WORKFLOW.md) |
| **Inspect evidence** | [Technical results](findings/PROJECT_RESULTS.md) · [Evidence index](evidence/EVIDENCE_INDEX.md) · [Demonstration and verification](demo/README.md) |

I maintain planning, engineering standards and accepted decisions in GitHub. Each change is scoped against current requirements, validated and documented for reuse.

<details>
<summary>Detailed investigation, source references and supporting records</summary>

- [Detailed investigation (PDF)](presentation/technical-investigation.pdf)
- [Clickable sources and evidence links](references/SOURCES.md)
- [Community references and engineering decisions](references/COMMUNITY-REFERENCES.md)
- [Workload-normalized electricity and API estimates](evidence/workload-cost-estimates.json)
- [Native Hermes optimization mechanisms](evidence/hermes-native-optimization.json)
- [Benchmark evidence](evidence/benchmark-dec30.json)
- [Recorded benchmark CSV](demo/benchmark-results.csv)

Run the packaged evidence check with Python 3:

```sh
python3 verify_evidence.py
```

This checks exported evidence, not an independent rerun of the historical production workload. The demonstrations identify what they actually execute. Private project content and exact proprietary instructions are withheld.

</details>

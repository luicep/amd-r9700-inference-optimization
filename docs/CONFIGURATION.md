# Configuration reference

## Recorded setup

| Parameter | Recorded value | Qualification |
|---|---|---|
| Hardware | Dual Radeon AI PRO R9700, 32 GiB each | Workstation inventory |
| CPU | Ryzen 7 9800X3D | Recorded earlier lab identity |
| OS | Fedora KDE | Recorded earlier lab identity |
| Model | qwen4-35b-a3b-ultra | Dec 15 earlier Strata lab; model file hash and quantization not recovered |
| Tensor parallelism | 2 | Selected config file only |
| Maximum model length | 1,048,576 | Selected config file only; tested input reached 979,317 |
| Maximum sequences | 16 | Selected config file only |
| KV cache dtype | i8 | Selected config file only |
| GPU headroom | 2,048 MiB | Selected config file only |
| Checkpoint slots | 32 | Selected config file only |
| Speculative tokens | 3 | Selected config file only |

The December 30 configuration export is not a runtime readback. These values describe the collected snapshot; do not treat them as a universally supported launch file. The exact later engine/model revision was not recovered. Verify option names against your engine and build.

## How to use the benchmark methodology

1. Confirm your hardware, device isolation, engine build and exact model identity.
2. Start with a conservative context/sequence capacity that fits your GPUs; change one variable at a time.
3. Compare a known input with cold and matching cached runs, using the same 512-output-token target.
4. Record time to first token, decode rate, elapsed time and combined output throughput separately.
5. Increase concurrency gradually and record thermal and power telemetry. Sustained cooling and long-context answer quality require separate validation.
6. Review [recorded results](../demo/benchmark-results.csv), [benchmark method](../demo/README.md) and [collected configuration](../evidence/benchmark-dec30.json).

The full source snapshot was not recovered. Do not assume the near-million-input capacity or throughput transfers to other hardware.

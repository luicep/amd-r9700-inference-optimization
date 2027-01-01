# Configuration and model/engine identity

| Setting | Historical recorded value | Meaning |
|---|---|---|
| Earlier engine | Strata, release build; commit identity in lab receipt | Dec 15 lab only |
| Earlier model label | qwen4-35b-a3b-ultra | Local alias, exact weights/quantization not recovered; do not infer exact model card |
| Later research | Radiance and SGLang comparison | Archived reference, not a same-machine controlled test |
| Tensor parallelism | 2 | Split eligible model tensors across two devices |
| Maximum context | 1,048,576 | Configured sequence ceiling, not guaranteed usable input |
| Maximum sequences | 16 | Scheduling capacity, not necessarily optimal |
| KV cache dtype | i8 | Recorded cache representation; engine-specific semantics |
| GPU headroom | 2,048 MiB | Reserved headroom parameter; confirm runtime interpretation |
| Checkpoint slots | 32 | Engine cache capacity setting |
| Speculative tokens | 3 | Draft/verification setting, affects speed and compatibility |

The selected file export is not a live readback; exact later engine binary, model weight hash, quantization, driver and ROCm build are unresolved in the exported evidence. Recover them from the actual runtime before comparing results. Do not infer later Radiance settings from the earlier Strata experiment.

[Earlier lab](../evidence/dec15-lab-identity.json) · [Recorded configuration](../configs/recorded-settings.json) · [Reference engine study](../evidence/radiance-reference.json)

## How to adapt

For one low-memory GPU choose a smaller supported model or quantization, then begin with short context and one request. Increase context until margin is adequate; only then vary concurrency. For more VRAM verify the limit using actual allocation, not an estimated model file size. For multi-GPU setups compare one GPU against two using equal model, quality and input settings; TP can reduce per-device weight pressure yet add communication overhead. Use the currently supported engine option names rather than copy-pasting this historical configuration.

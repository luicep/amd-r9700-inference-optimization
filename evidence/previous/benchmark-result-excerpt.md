# Original benchmark result excerpt

| Case | Prompt tok/s | Decode tok/s | TTFT s | First answer s | Total s | Capped |
| --- | --- | --- | --- | --- | --- | --- |
| short | n/a | 138.6 (133.3-139.1) n=3 | 0.10 (0.10-0.10) n=3 | not measured | 3.8 (3.8-3.9) n=3 | 3/3 |
| prompt-4k | 2975.5 (2954.8-2980.8) n=3 | 128.3 (116.2-139.7) n=3 | 1.37 (1.37-1.38) n=3 | not measured | 5.4 (5.0-5.8) n=3 | 3/3 |
| prompt-16k | 2813.7 (2786.9-2844.1) n=3 | 127.7 (122.0-131.9) n=3 | 5.82 (5.76-5.88) n=3 | not measured | 9.8 (9.7-10.1) n=3 | 3/3 |

Original saved benchmark report, December 15, 2026. It explicitly labels the run nonconforming because no model file could be hashed. Three repetitions per prompt size. Every displayed performance request reached the 512-token cap; no standardized benchmark claim.

# Case study evidence

Current presentation navigation. The original detailed evidence register below retains its exhibit numbering.

| Slide | Topic |
|---:|---|
| 1 | Cover / introduction |
| 2 | A local AI service, tested at workstation scale |
| 3 | I wanted to build an AI service I could control |
| 4 | I started with the question of data ownership |
| 5 | What does the same AI workload cost? |
| 6 | I also wanted projects to survive provider changes |
| 7 | Downloading model weights makes local AI possible |
| 8 | Choosing a model starts with the workload |
| 9 | The first hardware constraint was memory |
| 10 | I built around two graphics cards |
| 11 | How my local AI service handles a request |
| 12 | Four ways to make a model respond faster |
| 13 | Hermes helps reduce the work sent to the model |
| 14 | I used an archived benchmark to compare engines |
| 15 | My initial test revealed a waiting problem |
| 16 | I configured the workstation for larger tasks |
| 17 | I pushed the input toward the configured limit |
| 18 | The next question: could earlier work be reused? |
| 19 | A single service could handle several tasks at once |
| 20 | More workers were not always better |
| 21 | Heavy workloads exposed a cooling constraint |
| 22 | What if several workstations shared this service? |
| 23 | I would secure access at each layer |
| 24 | What a reproducible benchmark measures |
| 25 | What I achieved, and what remains to be proved |
| 26 | Sources and original evidence |

[Demonstrations and verification](../demo/README.md) · [Community references](../references/COMMUNITY-REFERENCES.md)

## Detailed investigation exhibit register

# Evidence index

Presentation exhibits trace to selected sanitized records and source excerpts. Conceptual diagrams illustrate the tested architecture, rather than documenting an unrecorded live event. Original raw evidence remains private.

## E01 - The lab: what happens when an AI answers?

**Observed result:** The Dec 15 test used a configured 65,536-token window and one server slot. That gives us a starting point for the lab.

**Interpretation and next step:** Measure prompt processing and output generation separately to see where the time goes.

**Evidence:** [evidence/previous/benchmark-result-excerpt.md](previous/benchmark-result-excerpt.md)

## E02 - December 15: establish a repeatable starting point

**Observed result:** Generation speed changed modestly, but the first-token delay grew with input size. All nine performance requests hit the 512-token cap.

**Interpretation and next step:** The longer wait identified prompt processing as a separate cost. The next experiments needed longer inputs and controlled cache comparisons.

**Evidence:** [evidence/previous/benchmark-result-excerpt.md](previous/benchmark-result-excerpt.md)

## E03 - A fast benchmark can still fail a check

**Observed result:** The benchmark report recorded one strict JSON-format check failure. It did not establish standardized model identity or a completed answer for capped tests.

**Interpretation and next step:** Keep those limitations visible and measure capacity and latency on their own terms.

**Evidence:** [evidence/previous/measurements.json](previous/measurements.json), [evidence/early-benchmark-scope.json](early-benchmark-scope.json)

## E04 - Configure the two GPUs for larger workloads

**Observed result:** The configuration records two-way parallelism, a 1,048,576-token limit and 16 simultaneous sequences. This is the saved file, not measured capacity.

**Interpretation and next step:** Instead of relying on the configured maximum, test progressively larger actual prompts.

**Evidence:** [evidence/benchmark-dec30.json](benchmark-dec30.json)

## E05 - December 30: extend the tested input sizes

**Observed result:** The near-million test processed 979,317 input tokens and returned 512 output tokens. That is a real workload, distinct from the configured limit.

**Interpretation and next step:** Capacity is established for these inputs. Now examine whether a repeated conversation avoids processing the same history again.

**Evidence:** [evidence/benchmark-dec30.json](benchmark-dec30.json)

## E06 - Cache reuse changes how long users wait

**Observed result:** The repeat went from 9.65 to 2.08 seconds (4.64× as fast). Decode rates were similar; most of the gain occurred before output generation.

**Interpretation and next step:** Repeat the same comparison at a much larger context to see whether the benefit persists.

**Evidence:** [evidence/benchmark-dec30.json](benchmark-dec30.json)

## E07 - Nearly one million tokens: the repeat takes 5.84 s

**Observed result:** The cached run reused 976,896 input tokens. First-token delay fell from 112.65 to 0.46 seconds; elapsed time fell about 95%.

**Interpretation and next step:** Long context now has measurable evidence. The next question is whether several independent requests can share the server efficiently.

**Evidence:** [evidence/benchmark-dec30.json](benchmark-dec30.json)

## E08 - Short prompts: more parallel work raises total output

**Observed result:** At 16 requests, the system produced 8,192 tokens in 5.15 seconds. Total throughput was about 4.74 times the single-request run.

**Interpretation and next step:** Aggregate output grew, but an individual request could wait longer. Test parallel work with large shared context too.

**Evidence:** [evidence/benchmark-dec30.json](benchmark-dec30.json)

## E09 - Long-context concurrency reveals a trade-off

**Observed result:** From 8 to 16 requests, aggregate rate increased only 6.5% while batch duration nearly doubled. Each request generated 512 tokens.

**Interpretation and next step:** Choose concurrency based on the actual workload rather than blindly increasing the worker count. Check hardware conditions at heavy load.

**Evidence:** [evidence/benchmark-dec30.json](benchmark-dec30.json)

## E10 - Hardware telemetry identifies a remaining constraint

**Observed result:** The cold run showed a large edge/junction gap on both cards. The fan service was active and enabled when collected on Dec 31.

**Interpretation and next step:** The measurements show why sustained workload qualification matters. They do not prove a safe long-term thermal limit or a historical fan curve.

**Evidence:** [evidence/benchmark-dec30.json](benchmark-dec30.json)

## Verification
Run `python3 verify_evidence.py` to check the retained exported evidence. This does not replay the original workload. Additional selected screening and design records include the original source SHA-256 where available.

## Visual final evidence additions

- [Workload-normalized electricity and API estimates](workload-cost-estimates.json)
- [Native Hermes optimization mechanisms](hermes-native-optimization.json)


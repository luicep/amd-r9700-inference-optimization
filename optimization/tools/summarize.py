#!/usr/bin/env python3
"""Recompute historical evidence figures only; no network, writes or hardware changes."""
import json
from pathlib import Path
E=Path(__file__).resolve().parents[2]/'evidence'
def load(name):return json.loads((E/name).read_text())
d=load('benchmark-dec30.json')
groups=[g for h in d['historical_runs'] for g in h['groups']]
cold=next(g for g in groups if g['phase']=='near-1m-cold')['recomputed']['wall_seconds']
warm=next(g for g in groups if g['phase']=='near-1m-cached')['recomputed']['wall_seconds']
best=max(g['recomputed']['aggregate_tok_s'] for g in groups)
assert cold>warm>0
print(json.dumps(dict(cold_seconds=cold,cached_seconds=warm,elapsed_reduction_pct=(1-warm/cold)*100,speed_ratio=cold/warm,best_aggregate_output_tokens_per_second=best),indent=2))

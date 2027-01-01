#!/usr/bin/env python3
"""Verify packaged observations, not historical execution or original file authenticity."""
import json, hashlib, math
from pathlib import Path
E=Path(__file__).resolve().parent/'evidence'
def load(n):return json.loads((E/n).read_text())
def require(ok,label):
    if not ok:raise SystemExit('FAIL: '+label)
    print('PASS: '+label)
for n,h in load('integrity.json').items():
    if hashlib.sha256((E/n).read_bytes()).hexdigest()!=h:raise SystemExit('FAIL: '+n)
print('PASS: evidence integrity')
x=load('benchmark-dec30.json')
runs=x['historical_runs']; groups=[g for r in runs for g in r['groups']]
for g in groups:
    q=g['request_metrics'];m=g['recomputed']
    require(sum(r['tokens'] for r in q)==m['completion_tokens'] and len(q)==m['requests'] and math.isclose(m['completion_tokens']/m['wall_seconds'],m['aggregate_tok_s'],rel_tol=1e-10),'group '+str(g['group'])+' '+g['phase'])
a=runs[0]['groups']; require(a[-1]['request_metrics'][0]['prompt_tokens']==979317,'near-million-token prompt')
require(max(g['recomputed']['aggregate_tok_s'] for g in runs[1]['groups'])>1591,'short prompt aggregate exceeds 1591 tokens/s')

# Recompute the workload-normalized costs from the archived telemetry and model prices.
cost=load('workload-cost-estimates.json')
require(cost['electricity_usd_per_kwh_assumption']==0.12,'approved electricity assumption')
require(hashlib.sha256((E/'benchmark-dec30.json').read_bytes()).hexdigest()==cost['benchmark_source_sha256'],'cost source matches benchmark')
for row in cost['rows']:
    g=next(g for g in runs[0]['groups'] if g['phase']==row['phase'])
    m=g['request_metrics'][0]
    require((m['prompt_tokens'],m['tokens'],m['cached_tokens'])==(row['input_tokens'],row['output_tokens'],row['cached_input_tokens']),'cost workload '+row['phase'])
    w=sum(a['mean'] for a in runs[0]['telemetry']['aggregates'] if a['phase']==row['phase'] and a['metric']=='watts')
    kwh=w*g['recomputed']['wall_seconds']/3600
    require(math.isclose(kwh*cost['electricity_usd_per_kwh_assumption'],row['gpu_electricity_usd_per_1000'],rel_tol=1e-10),'GPU electricity '+row['phase'])
    for v in cost['providers']:
        require(row['input_tokens']+row['output_tokens']<=v['context_window'],'published model capacity '+v['model'])
        usd=((row['input_tokens']-row['cached_input_tokens'])*v['input_per_million_usd']+row['cached_input_tokens']*v['cache_read_per_million_usd']+row['output_tokens']*v['output_per_million_usd'])/1000
        require(math.isclose(usd,row['api_estimate_usd_per_1000'][v['model']],rel_tol=1e-10),'API price arithmetic '+row['phase']+' '+v['model'])

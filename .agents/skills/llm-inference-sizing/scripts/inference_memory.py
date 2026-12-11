"""Theoretical dense weights and unsharded KV memory; not a runtime fit or throughput guarantee."""
import argparse,json,math

def estimate(parameters,weight_bits,layers,kv_heads,head_dim,kv_bits,tokens,sequences,reserve_gib=0):
    values=[parameters,weight_bits,layers,kv_heads,head_dim,kv_bits,tokens,sequences]
    if any(not math.isfinite(x) or x<=0 for x in values) or not math.isfinite(reserve_gib) or reserve_gib<0: raise ValueError('Positive finite inputs required; reserve >= 0')
    if any(int(x)!=x for x in (parameters,layers,kv_heads,head_dim,tokens,sequences)): raise ValueError('Counts must be integers')
    weight=parameters*weight_bits/8/2**30
    kv=2*layers*kv_heads*head_dim*(kv_bits/8)*tokens*sequences/2**30
    return {'weight_gib':weight,'kv_gib':kv,'reserve_gib':reserve_gib,'theoretical_total_gib':weight+kv+reserve_gib,'warning':'Unsharded; excludes quantization metadata, allocator overhead, fragmentation and workspace beyond supplied reserve. Benchmark actual runtime.'}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('parameters','layers','kv-heads','head-dim','tokens','sequences'): p.add_argument('--'+n,type=int,required=True)
    for n in ('weight-bits','kv-bits'): p.add_argument('--'+n,type=float,required=True)
    p.add_argument('--reserve-gib',type=float,default=0)
    try: print(json.dumps(estimate(**vars(p.parse_args())),indent=2))
    except ValueError as e: p.error(str(e))

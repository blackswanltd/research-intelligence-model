"""Transparent decision support; illustrative inputs, not calibrated predictions."""
import json, math
from pathlib import Path
from itertools import product
ROOT = Path(__file__).resolve().parent

def posterior(prior, evidence):
    if not 0 < prior < 1: raise ValueError('Prior must be between zero and one')
    logodds = math.log(prior/(1-prior)); groups=set(); trail=[]
    for e in evidence:
        group=e['independence_group']; lr=e['likelihood_ratio']
        if not math.isfinite(lr) or lr <= 0: raise ValueError('Invalid likelihood ratio')
        if group in groups:
            trail.append({'id':e['id'],'status':'excluded: shared source group'}); continue
        groups.add(group); logodds += math.log(lr)
        p = 1/(1+math.exp(-logodds)) if logodds>=0 else math.exp(logodds)/(1+math.exp(logodds))
        trail.append({'id':e['id'],'status':'included','posterior':p})
    return (1/(1+math.exp(-logodds)) if logodds>=0 else math.exp(logodds)/(1+math.exp(logodds))), trail

def rank(options, weights):
    if not weights or any(not math.isfinite(w) or w<0 for w in weights.values()) or sum(weights.values())<=0: raise ValueError('Invalid weights')
    result=[]
    for name, scores in options.items():
        if set(scores)!=set(weights) or any(not 0<=v<=100 for v in scores.values()): raise ValueError('Invalid scores')
        result.append({'option':name,'score':sum(scores[k]*w for k,w in weights.items())/sum(weights.values())})
    return sorted(result,key=lambda x:(-x['score'],x['option']))

def sensitivity(options, weights):
    wins={k:0 for k in options}; ties=0; count=0
    for factors in product((0.8,1,1.2),repeat=len(weights)):
        r=rank(options,{k:w*f for (k,w),f in zip(weights.items(),factors)}); count+=1
        if len(r)>1 and math.isclose(r[0]['score'],r[1]['score'],abs_tol=1e-9): ties+=1
        else: wins[r[0]['option']]+=1
    return {'scenarios':count,'unique_wins':wins,'ties':ties}

def run(case):
    p,trail=posterior(case['prior'],case['evidence'])
    return {'hypothesis':case['hypothesis'],'posterior_assumption_based':p,'evidence_audit':trail,'ranking':rank(case['options'],case['weights']),'sensitivity':sensitivity(case['options'],case['weights'])}

if __name__=='__main__':
    result=run(json.loads((ROOT/'case.json').read_text())); out=json.dumps(result,indent=2); (ROOT/'results.json').write_text(out+'\n'); print(out)

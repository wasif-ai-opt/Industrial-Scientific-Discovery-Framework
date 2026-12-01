"""Offline structural check; never a scientific novelty certification."""
import argparse
import csv
import json
import sys
from pathlib import Path

WEIGHTS = dict(significance=25, novelty=25, impact=15, methodology=15,
               validation=10, compute=5, development=5)
GATES = ('significance', 'novelty_review', 'validation_path', 'overlap', 'limitations')

def assess(c, evidence):
    errors = []
    ids = c.get('evidence_ids', [])
    if not isinstance(ids, list) or not ids or any(not isinstance(i, str) or i not in evidence for i in ids):
        errors.append('missing or unregistered evidence IDs')
    ratings = c.get('ratings', {})
    valid = isinstance(ratings, dict) and set(ratings) == set(WEIGHTS) and all(type(x) in (int, float) and 0 <= x <= 5 for x in ratings.values())
    if not valid:
        errors.append('ratings must cover seven criteria, each 0–5')
    score = sum(WEIGHTS[k] * ratings[k] / 5 for k in WEIGHTS) if valid else None
    gates = c.get('gates', {})
    if not isinstance(gates, dict) or set(gates) != set(GATES) or any(v not in ('pass','fail','unknown') for v in gates.values()):
        errors.append('invalid or incomplete gates')
    rationale = c.get('rating_rationale', {})
    if not isinstance(rationale, dict) or any(not str(rationale.get(k, '')).strip() for k in WEIGHTS):
        errors.append('missing rating rationale')
    for k in ('id','title','gap','hypothesis','validation_path'):
        if not isinstance(c.get(k), str) or not c[k].strip():
            errors.append('missing '+k)
    if not isinstance(c.get('closest_work'), list) or not c.get('closest_work'):
        errors.append('missing nearest-work record')
    if not isinstance(c.get('limitations'), list) or not c.get('limitations'):
        errors.append('missing limitations record')
    eligible = not errors and all(gates[k] == 'pass' for k in GATES) and score >= 80
    return dict(id=c.get('id'), score=score, eligible_for_human_review=eligible, errors=errors)

def test():
    c=dict(id='TEST',title='synthetic test only',gap='test',hypothesis='test',validation_path='test',closest_work=['test'],limitations=['test'],evidence_ids=['E1'],ratings={k:4 for k in WEIGHTS},rating_rationale={k:'test' for k in WEIGHTS},gates={k:'pass' for k in GATES})
    assert assess(c, {'E1'})['eligible_for_human_review']
    assert assess(c, {'E1'})['score']==80
    c['gates']['novelty_review']='unknown'
    assert not assess(c, {'E1'})['eligible_for_human_review']
    assert assess(c, set())['errors']
    print('PASS: score, hard gate and missing evidence tests (synthetic only).')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('register',nargs='?'); p.add_argument('evidence',nargs='?'); p.add_argument('--self-test',action='store_true'); a=p.parse_args()
    if a.self_test: test(); return 0
    if not a.register or not a.evidence: p.error('provide register and evidence CSV')
    candidates=json.loads(Path(a.register).read_text(encoding='utf-8'))
    if not isinstance(candidates,list) or any(not isinstance(c,dict) for c in candidates): p.error('register must be a JSON array of objects')
    with open(a.evidence,encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    evidence={r['id'] for r in rows if r.get('id') and r.get('url_or_doi') and r.get('supporting_claim')}
    if len({str(c.get('id')) for c in candidates})!=len(candidates): p.error('duplicate candidate IDs')
    results=[assess(c,evidence) for c in candidates]
    print(json.dumps({'note':'Structural check only; evidence and gates need human verification.','candidates':sorted(results,key=lambda r:(r['eligible_for_human_review'],r['score'] if r['score'] is not None else -1),reverse=True)},indent=2))
    return int(any(r['errors'] for r in results))

if __name__=='__main__': sys.exit(main())

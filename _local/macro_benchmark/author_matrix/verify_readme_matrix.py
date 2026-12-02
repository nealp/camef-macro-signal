import json
from pathlib import Path
import numpy as np

root=Path('_local/macro_benchmark/author_matrix')
rng=np.random.default_rng(250204592)
results=[]
for h in (35,70,140):
    with np.load(Path('_local/evidence/runs')/f'e{h}_full_zip/eval_test/pred.npz') as z:
        ids,t,types=z['ids'],z['target_scaled'],z['event_type']
    dates=np.array([event.split('/')[3][:8] for event in ids])
    _,month=np.unique([d[:6] for d in dates],return_inverse=True)
    n=month.max()+1
    draws=rng.integers(n,size=(20000,n))
    w=np.ones(len(ids))
    w[-5:]=2
    for backbone in ('chronos-2','timesfm-3'):
        same_no_text=[]
        for encoder in ('finbert','bge-small'):
            folder=root/f'{encoder}_{backbone}_{h}'
            metrics=json.loads((folder/'metrics.json').read_text())
            with np.load(folder/'predictions.npz') as z:
                assert np.array_equal(ids,z['ids'])
                losses={}
                for label,report_mse in metrics['test_mse'].items():
                    prediction=z[label]
                    assert prediction.shape==t.shape and np.isfinite(prediction).all()
                    loss=((prediction-t)**2).mean(axis=(1,2))
                    assert np.isclose(np.average(loss,weights=w),report_mse,rtol=1e-12,atol=0)
                    losses[label]=loss
                for seed in range(10):
                    donors=z[f'wrong_text_{seed}_ids']
                    assert set(donors)==set(ids)
                    assert all(d.split('/')[2]==x.split('/')[2] and d.split('/')[3]!=x.split('/')[3]
                               for d,x in zip(donors,ids,strict=True))
                same_no_text.append(z['no_text'])
            correct=losses['correct_text']
            wrong=np.mean([losses[f'wrong_text_{seed}'] for seed in range(10)],axis=0)
            outcome={}
            for baseline, control in [('no_text',losses['no_text']),('wrong_text_mean',wrong),('persistence',losses['persistence'])]:
                def ratio(mask):
                    return float(100*(np.dot(w[mask],correct[mask])/np.dot(w[mask],control[mask])-1))
                fbase=np.bincount(month,weights=w*correct)[draws].sum(axis=1)
                cbase=np.bincount(month,weights=w*control)[draws].sum(axis=1)
                bounds=np.quantile(100*(fbase/cbase-1),[.025,.975])
                outcome[baseline]={'relative_pct':ratio(np.ones(len(ids),dtype=bool)),
                                   'ci95_month_block':bounds.tolist(),
                                   'relative_pct_excluding_fomc':ratio(types!='4')}
            results.append(dict(encoder=encoder,backbone=backbone,horizon=h,
                                correct_mse=metrics['test_mse']['correct_text'],
                                no_text_mse=metrics['test_mse']['no_text'],
                                mean_wrong_mse=np.average(wrong,weights=w),comparisons=outcome))
        assert np.array_equal(*same_no_text)
assert len(results)==12
(root/'verified_summary.json').write_text(json.dumps(results,indent=2)+'\n')
for r in results:
    c=r['comparisons']
    print(r['horizon'],r['encoder'],r['backbone'],round(r['correct_mse'],8),
          *[round(c[k]['relative_pct'],2) for k in ('no_text','wrong_text_mean','persistence')],
          [round(x,2) for x in c['no_text']['ci95_month_block']],
          [round(x,2) for x in c['wrong_text_mean']['ci95_month_block']])

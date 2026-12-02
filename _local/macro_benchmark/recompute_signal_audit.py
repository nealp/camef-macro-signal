import json
import sys
from pathlib import Path

import numpy as np

root = Path('_local/evidence/runs')
output = Path('_local/macro_benchmark')
sys.path.insert(0, str(Path.cwd() / 'eventtslm_repro'))
from recompute import score

def load(name, fields):
    with np.load(root / name / 'eval_test/pred.npz') as z:
        return [z[k] for k in fields]

def errors(prediction, target):
    return ((prediction - target) ** 2).mean(axis=(1, 2))

text_results = []
for h in (35, 70, 140):
    for seed in (0, 1, 2):
        names = [f't{h}_{arm}_zip_s{seed}_stage1_e30' for arm in ('full','notext')]
        names += [f'y{h}_{scheme}_zip_s{seed}_e30' for scheme in ('all','type')]
        ids, event_type, target = load(names[0], ('ids','event_type','target_scaled'))
        arms = []
        for name in names:
            ids2, text_ids, pred, target2 = load(name, ('ids','text_ids','pred_scaled','target_scaled'))
            assert np.array_equal(ids, ids2) and np.array_equal(target, target2)
            if name.startswith('y'):
                assert np.all(ids != text_ids)
            arms.append(errors(pred, target))
        for subset, keep in [('all', np.ones(len(ids), dtype=bool)), ('excluding_fomc', event_type != '4')]:
            # Keep the original batch weights even when removing examples.
            weight = np.ones(len(ids))
            weight[-5:] = 2
            full, removed, wrong, wrong_type = [float(np.average(e[keep], weights=weight[keep])) for e in arms]
            text_results.append(dict(horizon=h, seed=seed, subset=subset, n=int(keep.sum()), full=full, no_text=removed, wrong=wrong, wrong_type=wrong_type))

(output / 'text_timing_audit.json').write_text(json.dumps(text_results, indent=2) + '\n')
for h in (35,70,140):
    for subset in ('all','excluding_fomc'):
        rows = [r for r in text_results if r['horizon']==h and r['subset']==subset]
        avg = {k: np.mean([r[k] for r in rows]) for k in ('full','no_text','wrong','wrong_type')}
        print(h, subset, rows[0]['n'], {k:round((avg[k]/avg['no_text']-1)*100,2) for k in ('full','wrong','wrong_type')})

if len(sys.argv) < 2:
    sys.exit()

import torch
from macro_price_benchmark import forecaster
torch.set_num_threads(4)
h = 140
fields = ('ids','seq_raw','target_raw')
combined = [load(name, fields) for name in ('m140_train_zip','m140_vali_zip','e140_full_zip')]
ids, raw_x, raw_y = [np.concatenate(part) for part in zip(*combined)]
dates = np.array([i.split('/')[3][:8] for i in ids])
order = np.argsort(dates, kind='stable')
assert all(np.array_equal(raw_x[i],raw_x[j]) and np.array_equal(raw_y[i],raw_y[j])
           for i,j in zip(order[:-1],order[1:]) if dates[i]==dates[j])
_, first = np.unique(dates[order], return_index=True)
keep = order[first]
dates, raw_x, raw_y = dates[keep], raw_x[keep], raw_y[keep]
train = dates < '20181218'
valid = (dates >= '20190115') & (dates < '20211218')
test = dates >= '20220115'
def bar_keys(array):
    return set(map(tuple, array.transpose(0,2,1).reshape(-1,4)))

# OHLC values match byte for byte for overlapping windows in these exports.
bars = [bar_keys(np.concatenate((raw_x[m],raw_y[m]), axis=2)) for m in (train,valid,test)]
validation_overlap = bars[1] & (bars[0] | bars[2])
validation_removed = 0
for i in np.flatnonzero(valid):
    if validation_overlap.intersection(bar_keys(np.concatenate((raw_x[i:i+1], raw_y[i:i+1]), axis=2))):
        valid[i] = False
        validation_removed += 1
bars[1] = bar_keys(np.concatenate((raw_x[valid], raw_y[valid]), axis=2))
overlaps = [len(bars[a]&bars[b]) for a,b in ((0,1),(0,2),(1,2))]
assert overlaps == [0,0,0], overlaps
values = np.concatenate((raw_x[train],raw_y[train]),axis=2)
center, scale = values.mean(axis=(0,2))[None,:,None], values.std(axis=(0,2))[None,:,None]
x,y = (raw_x-center)/scale,(raw_y-center)/scale
def features(x,f):
    close=x[:,:,-1]
    return np.concatenate([close-x[:,:,0],close-x[:,:,-5],np.diff(x,axis=-1).std(axis=-1),
                           f[:,:,0]-close,f[:,:,-1]-close,f.mean(axis=-1)-close],axis=1)
def mse(a,b):
    return float(((a-b)**2).mean())

# Every configuration uses the same nonoverlapping candidate dates.
eligible=[]
occupied=set()
for i in np.flatnonzero(test):
    window=bar_keys(raw_y[i:i+1])
    if not occupied.intersection(window):
        eligible.append(i)
        occupied.update(window)
eligible=np.array(eligible)
actual_bps=10_000*(raw_y[eligible,3,-1]/raw_y[eligible,0,1]-1)
def trade(long):
    gross=np.where(long,actual_bps,0)
    return dict(signals=int(long.sum()), gross_bps=float(gross.mean()),
                hit_rate=float((actual_bps[long] > 0).mean()) if long.any() else None,
                net_bps={str(cost):float((gross-cost*long).mean()) for cost in (0,2,5,10)})

path=Path.home()/'.cache/huggingface/hub'
models={
 'chronos-2': path/'models--amazon--chronos-2/snapshots/29ec3766d36d6f73f0696f85560a422f50e8498c',
 'timesfm-3': path/'models--google--timesfm-3.0-pytorch/snapshots/43046b85ec22d584a13f8098c2ed39c889e129c2'}
results=dict(counts=[int(m.sum()) for m in (train,valid,test)],
             dates=[[dates[m][0],dates[m][-1]] for m in (train,valid,test)],
             shared_bars=overlaps, validation_windows_removed=validation_removed, trade_dates=int(len(eligible)),
             persistence_mse=mse(x[test,:,-1:],y[test]), flat=trade(np.zeros(len(eligible),dtype=bool)),
             always_long=trade(np.ones(len(eligible),dtype=bool)), models={})
for name, checkpoint in models.items():
    predict=forecaster(name,checkpoint,16)
    use=train|valid|test
    base=np.full_like(y,np.nan)
    with torch.inference_mode():
        base[use]=predict(x[use].astype(np.float32),h)
    assert np.isfinite(base[use]).all()
    f=features(x,base)
    fscale=f[train].std(axis=0)
    fscale[fscale==0]=1
    f=(f-f[train].mean(axis=0))/fscale
    fit=f[train]
    residual=(y[train]-base[train]).reshape(len(fit),-1)
    intercept=residual.mean(axis=0)
    gram=fit.T@fit
    rhs=fit.T@(residual-intercept)
    candidates=[]
    for alpha in (.01,.1,1.,10.,100.,1000.):
        beta=np.linalg.solve(gram+alpha*np.eye(gram.shape[0]),rhs)
        forecast=base+(f@beta+intercept).reshape(y.shape)
        candidates.append((mse(forecast[valid],y[valid]),alpha,forecast))
    vmse,alpha,cal=min(candidates,key=lambda item:item[0])
    results['models'][name]={'alpha':alpha}
    for label,forecast in [('raw',base),('calibrated',cal)]:
        p=forecast[eligible]*scale+center
        decision=p[:,3,-1]>p[:,0,0]
        results['models'][name][label]={'mse':mse(forecast[test],y[test]),
                                       'trade':trade(decision)}
    np.savez_compressed(output/f'{name}_chronological_140.npz', dates=dates[test],
                        target_scaled=y[test], raw_scaled=base[test], calibrated_scaled=cal[test],
                        simulated_trade_dates=dates[eligible], scaler_center=center, scaler_scale=scale, simulated_actual_bps=actual_bps)
    (output/'chronological_140_audit.json').write_text(json.dumps(results,indent=2)+'\n')
    print(name,results['models'][name],flush=True)
print(results,flush=True)

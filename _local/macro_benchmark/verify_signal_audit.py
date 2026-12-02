import json
from pathlib import Path
import numpy as np

p=Path('_local/macro_benchmark')
report=json.loads((p/'chronological_140_audit.json').read_text())
assert report['shared_bars']==[0,0,0]
with np.load(p/'chronos-2_chronological_140.npz') as z:
    dates=z['dates']
    dates_trade=z['simulated_trade_dates']
    actual_bps=z['simulated_actual_bps']
    assert len(dates)==report['counts'][2] and len(set(dates))==len(dates)
    assert len(dates_trade)==report['trade_dates'] and set(dates_trade)<=set(dates)
    assert np.isclose(actual_bps.mean()-5,report['always_long']['net_bps']['5'])
    data={}
    for name in ('m140_train_zip','m140_vali_zip','e140_full_zip'):
        with np.load(Path('_local/evidence/runs')/name/'eval_test/pred.npz') as source:
            for id_,context in zip(source['ids'],source['seq_raw']):
                data[id_.split('/')[3][:8]]=context[:,-1:]
    last=(np.stack([data[d] for d in dates])-z['scaler_center'])/z['scaler_scale']
    base=((last-z['target_scaled'])**2).mean(axis=(1,2))
    assert np.isclose(base.mean(),report['persistence_mse'])
rng=np.random.default_rng(250204592)
_, gm=np.unique([d[:6] for d in dates],return_inverse=True)
_, gt=np.unique([d[:6] for d in dates_trade],return_inverse=True)
counts=np.bincount(gt)
samples_m=rng.integers(len(np.unique(gm)),size=(20000,len(np.unique(gm))))
samples_t=rng.integers(len(counts),size=(20000,len(counts)))
base_b=np.bincount(gm,weights=base)[samples_m].sum(axis=1)
always=actual_bps-5
print('Counts, ranges, opportunities:',report['counts'],report['dates'],report['trade_dates'])
def q(values):
    return np.quantile(values,[.025,.975]).round(2).tolist()
print('Always long at 5 bps',always.mean(),q(np.bincount(gt,weights=always)[samples_t].sum(axis=1)/counts[samples_t].sum(axis=1)))
for name, arms in report['models'].items():
    with np.load(p/f'{name}_chronological_140.npz') as z:
        assert np.array_equal(z['dates'],dates)
        assert np.array_equal(z['simulated_trade_dates'],dates_trade)
        assert np.array_equal(z['simulated_actual_bps'],actual_bps)
        tid=np.searchsorted(dates,dates_trade)
        for variant in ('raw','calibrated'):
            prediction=z[f'{variant}_scaled']
            e=((prediction-z['target_scaled'])**2).mean(axis=(1,2))
            assert np.isclose(e.mean(),arms[variant]['mse'])
            mci=q(100*(np.bincount(gm,weights=e)[samples_m].sum(axis=1)/base_b-1))
            raw=(prediction[tid]*z['scaler_scale']+z['scaler_center'])
            buy=raw[:,3,-1]>raw[:,0,0]
            net=np.where(buy,actual_bps-5,0)
            assert buy.sum()==arms[variant]['trade']['signals']
            assert np.isclose(net.mean(),arms[variant]['trade']['net_bps']['5'])
            sample_counts=counts[samples_t].sum(axis=1)
            tci=q(np.bincount(gt,weights=net)[samples_t].sum(axis=1)/sample_counts)
            aci=q(np.bincount(gt,weights=net-always)[samples_t].sum(axis=1)/sample_counts)
            print(name,variant,'MSE',e.mean(),'change',100*(e.mean()/base.mean()-1),'ci',mci,'trades',int(buy.sum()),'net',net.mean(),'vs flat ci',tci,'vs long ci',aci)

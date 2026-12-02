import json
from pathlib import Path
import numpy as np

root=Path('_local/evidence/runs')
h=140
def load(name):
    return np.load(root/name/'eval_test/pred.npz')
with load('e140_full_zip') as z:
    ids, event_type, raw = z['ids'],z['event_type'],z['target_raw']
    center,scale=z['scaler_mean'][None,:,None],z['scaler_scale'][None,:,None]
dates=np.array([entry.split('/')[3][:8] for entry in ids])
eligible=[]
used=set()
used_dates=set()
for i in np.argsort(dates,kind='stable'):
    if event_type[i]=='4' or dates[i] in used_dates:
        continue
    bars=set(map(tuple,raw[i].T))
    if used.isdisjoint(bars):
        eligible.append(i)
        used.update(bars)
        used_dates.add(dates[i])
eligible=np.array(eligible)
real=10000*(raw[eligible,3,-1]/raw[eligible,0,1]-1)
output={}
for label in ('full','no_text','same_type_wrong'):
    vals=[]
    for seed in (0,1,2):
        name={'full':f't140_full_zip_s{seed}_stage1_e30','no_text':f't140_notext_zip_s{seed}_stage1_e30','same_type_wrong':f'y140_type_zip_s{seed}_e30'}[label]
        with load(name) as z:
            assert np.array_equal(z['ids'],ids) and np.array_equal(z['target_raw'],raw)
            forecast=z['pred_scaled'][eligible]*scale+center
        buy=forecast[:,3,-1]>forecast[:,0,0]
        vals.append({'signals':int(buy.sum()),'net_bps':float(np.where(buy,real-5,0).mean())})
    output[label]=vals
result={'opportunities':len(eligible),'always_long_bps':float((real-5).mean()),'arms':output}
Path('_local/macro_benchmark/text_trading_audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)

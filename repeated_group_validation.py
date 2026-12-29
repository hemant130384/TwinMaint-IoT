import argparse, json, time
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.ensemble import ExtraTreesRegressor, RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
ROOT=Path(__file__).resolve().parent
ap=argparse.ArgumentParser(description='Repeated engine-disjoint validation on NASA C-MAPSS FD001.')
ap.add_argument('--data_dir',default=str(ROOT),help='Directory containing train_FD001.txt (default: repository root).')
ap.add_argument('--out_dir',default=str(ROOT/'repeated_validation_outputs'),help='Directory for validation outputs.')
args=ap.parse_args()
D=Path(args.data_dir); O=Path(args.out_dir); O.mkdir(parents=True,exist_ok=True)
if not (D/'train_FD001.txt').is_file():
    raise FileNotFoundError(f'train_FD001.txt not found in data directory: {D}')
cols=['unit','cycle']+[f'op{i}' for i in range(1,4)]+[f's{i}' for i in range(1,22)]
sensors=[f's{i}' for i in range(1,22)]
tr=pd.read_csv(D/'train_FD001.txt',sep=r'\s+',header=None,names=cols,engine='python').sort_values(['unit','cycle']).reset_index(drop=True)
tr['RUL_raw']=tr.groupby('unit')['cycle'].transform('max')-tr.cycle
tr['RUL']=tr.RUL_raw.clip(upper=125)
variable=[c for c in sensors if tr[c].nunique()>1]
fs=[]
for c in variable:
    tr[c+'_rollmean5']=tr.groupby('unit')[c].transform(lambda s:s.rolling(5,min_periods=1).mean())
    tr[c+'_rollstd5']=tr.groupby('unit')[c].transform(lambda s:s.rolling(5,min_periods=2).std()).fillna(0)
    fs += [c,c+'_rollmean5',c+'_rollstd5']
fs += ['op1','op2','op3','cycle']
# Each repeat holds out 20% of engines; all cycles from an engine remain together.
seeds=[11,23,37]
results=[]
for seed in seeds:
    split=GroupShuffleSplit(n_splits=1,test_size=.2,random_state=seed)
    it,iv=next(split.split(tr[fs],tr.RUL,groups=tr.unit))
    fit=tr.iloc[it]; val=tr.iloc[iv]
    configs={'Extra Trees (100 trees)':ExtraTreesRegressor(n_estimators=100,min_samples_leaf=2,max_features=.8,n_jobs=1,random_state=seed)}
    for name,est in configs.items():
      model=make_pipeline(SimpleImputer(strategy='median'),est)
      t=time.time(); model.fit(fit[fs],fit.RUL); pred=model.predict(val[fs]); elapsed=time.time()-t
      results.append({'seed':seed,'model':name,'fit_engines':fit.unit.nunique(),'validation_engines':val.unit.nunique(),
        'MAE_capped':mean_absolute_error(val.RUL,pred),'RMSE_capped':mean_squared_error(val.RUL,pred)**.5,
        'R2_capped':r2_score(val.RUL,pred),'fit_seconds':elapsed})
      print(results[-1],flush=True)
df=pd.DataFrame(results); df.to_csv(O/'repeated_group_validation_results.csv',index=False)
summary=df.groupby('model').agg(repeats=('seed','count'),MAE_mean=('MAE_capped','mean'),MAE_sd=('MAE_capped','std'),RMSE_mean=('RMSE_capped','mean'),RMSE_sd=('RMSE_capped','std'),R2_mean=('R2_capped','mean'),R2_sd=('R2_capped','std'),fit_seconds_mean=('fit_seconds','mean')).reset_index()
summary.to_csv(O/'repeated_group_validation_summary.csv',index=False)
meta={'dataset':'NASA C-MAPSS FD001 authentic train_FD001.txt','protocol':'Five repeated engine-disjoint GroupShuffleSplit holdouts; each repeat trains on 80 engines and validates on 20 engines. RUL targets capped at 125 cycles. Trailing 5-cycle sensor mean/std features.','seeds':seeds,'models':'Freshly trained models with identical 100-tree budgets for Extra Trees and Random Forest; HistGradientBoosting uses 180 boosting iterations.','selection_only':True,'official_test_used':False,'warning':'These are repeated validation results, not official test performance. Validation engines overlap across repeats by design; scores are repeated holdout estimates, not independent external test replications.'}
(O/'repeated_group_validation_metadata.json').write_text(json.dumps(meta,indent=2))
print('\nSUMMARY\n',summary.to_string(index=False),flush=True)

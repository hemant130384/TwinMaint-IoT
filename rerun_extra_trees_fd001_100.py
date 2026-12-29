import argparse, json, hashlib, time
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
COLS=['unit','cycle']+[f'op{i}' for i in range(1,4)]+[f's{i}' for i in range(1,22)]
SENSORS=[f's{i}' for i in range(1,22)]
def read(p):
 d=pd.read_csv(p,sep=r'\s+',header=None,names=COLS,engine='python').sort_values(['unit','cycle']).reset_index(drop=True)
 assert d.shape[1]==26 and not d.isna().any().any() and not d.duplicated(['unit','cycle']).any()
 return d
def features(d, sensors):
 o=d.copy(); fs=[]
 for c in sensors:
  grp=o.groupby('unit')[c]
  o[c+'_rollmean5']=grp.transform(lambda s:s.rolling(5,min_periods=1).mean())
  o[c+'_rollstd5']=grp.transform(lambda s:s.rolling(5,min_periods=2).std()).fillna(0)
  fs += [c,c+'_rollmean5',c+'_rollstd5']
 fs += ['op1','op2','op3','cycle']
 return o,fs
def met(y,p): return {'MAE':float(mean_absolute_error(y,p)),'RMSE':float(mean_squared_error(y,p)**.5),'R2':float(r2_score(y,p))}
def nasa(y,p):
 e=np.asarray(p)-np.asarray(y); return float(np.sum(np.where(e<0,np.exp(-e/13)-1,np.exp(e/10)-1)))
ap=argparse.ArgumentParser(); ap.add_argument('--data_dir',required=True); ap.add_argument('--out',required=True); a=ap.parse_args()
out=Path(a.out); out.mkdir(parents=True,exist_ok=True); data=Path(a.data_dir)
t0=time.time(); tr=read(data/'train_FD001.txt'); te=read(data/'test_FD001.txt')
tr['RUL_raw']=tr.groupby('unit').cycle.transform('max')-tr.cycle; tr['RUL']=tr.RUL_raw.clip(upper=125)
rul=pd.read_csv(data/'RUL_FD001.txt',sep=r'\s+',header=None).iloc[:,0].to_numpy(float)
lastcy=te.groupby('unit').cycle.transform('max'); units=np.sort(te.unit.unique()); rulmap=dict(zip(units,rul)); te['RUL']=lastcy-te.cycle+te.unit.map(rulmap)
var=[c for c in SENSORS if tr[c].nunique(dropna=False)>1]
tr,fs=features(tr,var); te,_=features(te,var)
s1=GroupShuffleSplit(n_splits=1,test_size=.2,random_state=42); ifit,ihold=next(s1.split(tr[fs],tr.RUL,groups=tr.unit)); fit=tr.iloc[ifit].copy(); hold=tr.iloc[ihold].copy()
s2=GroupShuffleSplit(n_splits=1,test_size=.5,random_state=43); isel,ical=next(s2.split(hold[fs],hold.RUL,groups=hold.unit)); sel=hold.iloc[isel].copy(); cal=hold.iloc[ical].copy()
assert len(set(fit.unit)&set(sel.unit))==0 and len(set(fit.unit)&set(cal.unit))==0 and len(set(sel.unit)&set(cal.unit))==0
model=make_pipeline(SimpleImputer(strategy='median'),ExtraTreesRegressor(n_estimators=100,min_samples_leaf=2,max_features=.8,n_jobs=1,random_state=42))
tfit=time.time(); model.fit(fit[fs],fit.RUL); fit_s=time.time()-tfit
sp=model.predict(sel[fs]); cp=model.predict(cal[fs]); resid=np.abs(cal.RUL.to_numpy()-cp)
# Engine-level max residual scores, exact finite sample rank for 90% nominal coverage.
calpred=cal[['unit','cycle']].copy(); calpred['abs_resid']=resid
engine_scores=calpred.groupby('unit').abs_resid.max().to_numpy(); rank=min(len(engine_scores),int(np.ceil((len(engine_scores)+1)*.9))); q=float(np.sort(engine_scores)[rank-1])
# Test prediction all cycles and terminal snapshots.
testpred=model.predict(te[fs]); te_eval=te[['unit','cycle','RUL']].copy(); te_eval['predicted_RUL']=testpred
terminal=te_eval.sort_values(['unit','cycle']).groupby('unit',as_index=False).tail(1).sort_values('unit')
y=terminal.RUL.to_numpy(); p=terminal.predicted_RUL.to_numpy(); tm=met(y,p); tm['NASA_asymmetric_score_sum']=nasa(y,p)
# Alert thresholds: first point prediction <= threshold on each observed trajectory.
alert_sens=[]
for h in [20,30,40,50,60]:
 cats=[]; rows=[]
 for unit,g in te_eval.assign(pred= testpred).groupby('unit'):
  hit=g[g.pred<=h].sort_values('cycle')
  if len(hit):
   z=hit.iloc[0]; within=float(z.RUL)<=30
   cats.append('within' if within else 'early'); rows.append({'unit':int(unit),'first_alert_cycle':int(z.cycle),'true_RUL_at_first_alert_evaluation_only':float(z.RUL),'category':'within_warning_horizon' if within else 'early_warning'})
  else: cats.append('no_alert'); rows.append({'unit':int(unit),'first_alert_cycle':None,'true_RUL_at_first_alert_evaluation_only':None,'category':'no_alert'})
 alert_sens.append({'threshold':h,'engines_alerted':len(cats)-cats.count('no_alert'),'first_alert_true_RUL_0_to_30':cats.count('within'),'first_alert_earlier_than_30':cats.count('early'),'no_alert_in_observed_prefix':cats.count('no_alert')})
 if h==30: pd.DataFrame(rows).to_csv(out/'alerts_threshold_30.csv',index=False)
# terminal intervals and empirical coverage
lo=np.maximum(0,p-q); hi=np.maximum(0,p+q); coverage=((y>=lo)&(y<=hi))
summary={'dataset':'NASA C-MAPSS FD001','protocol':'Exact seed-42 engine-disjoint 80/10/10 split; Extra Trees 100 trees (fresh reproducibility/sensitivity rerun); trailing five-cycle sensor statistics; train RUL capped at 125 cycles.','fit_engines':int(fit.unit.nunique()),'selection_engines':int(sel.unit.nunique()),'calibration_engines':int(cal.unit.nunique()),'test_engines':int(te.unit.nunique()),'fit_seconds':fit_s,'selection_MAE_capped':float(mean_absolute_error(sel.RUL,sp)),'calibration_engine_max_residuals':{str(int(u)):float(v) for u,v in zip(sorted(cal.unit.unique()),engine_scores)},'engine_level_q90_cycles':q,'finite_sample_rank':rank,'official_test_terminal_snapshot':{'engines':len(terminal),**tm},'terminal_interval':{'empirical_coverage':float(coverage.mean()),'mean_width_cycles':float(np.mean(hi-lo))},'alert_sensitivity':alert_sens,'runtime_total_seconds':time.time()-t0}
(out/'fresh_rerun_summary.json').write_text(json.dumps(summary,indent=2)); pd.DataFrame({'unit':terminal.unit,'last_cycle':terminal.cycle,'true_RUL_eval_only':y,'predicted_RUL':p}).to_csv(out/'official_test_terminal_predictions.csv',index=False)
te_eval.assign(predicted_RUL=testpred).to_csv(out/'test_cycle_predictions_evaluation_only.csv',index=False)
print(json.dumps(summary,indent=2))

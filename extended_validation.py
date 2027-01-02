import json, time
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold, GroupShuffleSplit
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from twinmaint_fd001_validated import read_cmapss, add_train_target, add_features, SENSORS, COLS

ROOT=Path(__file__).resolve().parent  # repository-rooted paths for reproducible execution
DATA=ROOT
OUT=ROOT/'extended_validation_outputs'
OUT.mkdir(parents=True, exist_ok=True)
train=add_train_target(read_cmapss(DATA/'train_FD001.txt'),125)
variable=[c for c in SENSORS if train[c].nunique(dropna=False)>1]
train, feats=add_features(train,variable,5)

def met(y,p):
 return {'MAE':float(mean_absolute_error(y,p)), 'RMSE':float(np.sqrt(mean_squared_error(y,p))), 'R2':float(r2_score(y,p))}

# Five-fold GroupKFold; 100-tree ET to make the expanded grouped evaluation tractable.
t0=time.time(); rows=[]
cv=GroupKFold(n_splits=5)
for fold,(itr,iva) in enumerate(cv.split(train[feats],train.RUL,groups=train.unit),1):
 tr,va=train.iloc[itr],train.iloc[iva]
 model=make_pipeline(SimpleImputer(strategy='median'),ExtraTreesRegressor(n_estimators=100,min_samples_leaf=2,max_features=.8,n_jobs=4,random_state=42))
 model.fit(tr[feats],tr.RUL); p=model.predict(va[feats])
 rows.append({'fold':fold,'fit_engines':int(tr.unit.nunique()),'validation_engines':int(va.unit.nunique()),**met(va.RUL,p)})
 pd.DataFrame(rows).to_csv(OUT/'five_fold_group_cv_progress.csv',index=False)
cvdf=pd.DataFrame(rows); cvdf.to_csv(OUT/'five_fold_group_cv.csv',index=False)
summary={c:{'mean':float(cvdf[c].mean()),'sd':float(cvdf[c].std(ddof=1))} for c in ['MAE','RMSE','R2']}
(OUT/'five_fold_group_cv_summary.json').write_text(json.dumps({'protocol':'5-fold GroupKFold by engine; Extra Trees 100 trees; seed 42; 5-cycle trailing features; training RUL cap 125; no official test used','folds':rows,'summary':summary,'runtime_seconds':time.time()-t0},indent=2))
print('CV_DONE',json.dumps(summary),flush=True)

# Larger disjoint calibration diagnostic: 70 fit / 10 auxiliary validation / 20 calibration engines.
# The auxiliary validation engines are scored descriptively; they are not used to tune or select the fixed model.
split=GroupShuffleSplit(n_splits=1,test_size=.30,random_state=42)
i_fit, i_hold=next(split.split(train[feats],train.RUL,groups=train.unit))
fit=train.iloc[i_fit]; hold=train.iloc[i_hold]
split2=GroupShuffleSplit(n_splits=1,test_size=2/3,random_state=142)
i_aux,i_cal=next(split2.split(hold[feats],hold.RUL,groups=hold.unit))
aux=hold.iloc[i_aux]; cal=hold.iloc[i_cal]
assert not(set(fit.unit)&set(aux.unit) or set(fit.unit)&set(cal.unit) or set(aux.unit)&set(cal.unit))
model=make_pipeline(SimpleImputer(strategy='median'),ExtraTreesRegressor(n_estimators=400,min_samples_leaf=2,max_features=.8,n_jobs=4,random_state=42))
t0=time.time(); model.fit(fit[feats],fit.RUL)
aux_pred=model.predict(aux[feats]); cal_pred=model.predict(cal[feats])
aux_metrics=met(aux.RUL,aux_pred)
cal_df=cal[['unit','cycle','RUL_raw','RUL']].copy(); cal_df['prediction']=cal_pred; cal_df['abs_residual']=(cal_df.RUL_raw-cal_df.prediction).abs()
scores=cal_df.groupby('unit').abs_residual.max().sort_values().to_numpy()
rank=int(np.ceil((len(scores)+1)*.90)); q=float(scores[min(rank,len(scores))-1])
# terminal official test predictions using the model trained only on fit engines
from twinmaint_fd001_validated import add_test_target, nasa_score
te=add_test_target(read_cmapss(DATA/'test_FD001.txt'),DATA/'RUL_FD001.txt')
te,_=add_features(te,variable,5)
last=te.sort_values(['unit','cycle']).groupby('unit',as_index=False).tail(1).sort_values('unit')
p=model.predict(last[feats]); y=last.RUL.to_numpy()
coverage=float(np.mean((y>=np.maximum(0,p-q))&(y<=p+q)))
width=float(np.mean((p+q)-np.maximum(0,p-q)))
calres={'protocol':'70 fit / 10 auxiliary validation / 20 engine-level calibration; all engine-disjoint; Extra Trees 400 trees; seed 42; auxiliary validation is descriptive only and is not used for hyperparameter tuning or model selection; q90 max-residual finite-sample order statistic; official test evaluated only after calibration','fit_engines':int(fit.unit.nunique()),'auxiliary_validation_engines':int(aux.unit.nunique()),'auxiliary_validation_metrics':aux_metrics,'calibration_engines':int(cal.unit.nunique()),'calibration_engine_max_residuals':{str(k):float(v) for k,v in cal_df.groupby('unit').abs_residual.max().items()},'finite_sample_rank':rank,'q90_cycles':q,'official_test_terminal_snapshot':{'MAE':float(mean_absolute_error(y,p)),'RMSE':float(np.sqrt(mean_squared_error(y,p))),'R2':float(r2_score(y,p)),'NASA_asymmetric_score_sum':nasa_score(y,p)},'terminal_test_empirical_coverage':coverage,'mean_zero_clipped_interval_width_cycles':width,'runtime_seconds':time.time()-t0,'caveat':'This is a separate 70/10/20 sensitivity protocol, not a direct replacement for the 80/10/10 headline model. The 10-engine auxiliary validation partition is descriptive only, not a model-selection partition. Empirical coverage on one benchmark test set is not a formal deployment guarantee; exchangeability remains an assumption.'}
(OUT/'larger_calibration_diagnostic.json').write_text(json.dumps(calres,indent=2))
cal_df.to_csv(OUT/'calibration_engine_residuals.csv',index=False)
print('CAL_DONE',json.dumps(calres),flush=True)

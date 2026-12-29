"""
TwinMaint-IoT — leakage-aware C-MAPSS FD001 baseline experiment runner.

Input files:
  train_FD001.txt, test_FD001.txt, RUL_FD001.txt
Run from the repository root (the NASA data files are stored here):
  python twinmaint_fd001_validated.py --data_dir . --output_dir results_fd001

Important:
- This script does NOT claim a digital-twin deployment. It evaluates RUL models and
  exports a replayable per-engine state table as a prototype artifact.
- Train/validation separation is by engine ID, never by individual rows.
- The official test set is evaluated only after model fitting.
- Training RUL is capped at --rul_cap. Test labels remain uncapped; therefore
  predictions are not clipped when computing test metrics.
"""
import argparse, json, hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor, ExtraTreesRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

COLS = ["unit", "cycle"] + [f"op{i}" for i in range(1,4)] + [f"s{i}" for i in range(1,22)]
SENSORS = [f"s{i}" for i in range(1,22)]

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def read_cmapss(path):
    df=pd.read_csv(path, sep=r"\s+", header=None, names=COLS, engine="python")
    if df.shape[1] != 26 or df.isna().any().any():
        raise ValueError(f"Unexpected schema or missing values in {path}: {df.shape}")
    if not np.isfinite(df.to_numpy(dtype=float)).all():
        raise ValueError(f"Non-finite values in {path}")
    if (df["cycle"] <= 0).any():
        raise ValueError("Cycle values must be positive.")
    if df.duplicated(["unit","cycle"]).any():
        raise ValueError("Duplicate engine-cycle records found.")
    return df.sort_values(["unit","cycle"]).reset_index(drop=True)

def add_train_target(df, cap):
    out=df.copy()
    terminal=out.groupby("unit")["cycle"].transform("max")
    out["RUL_raw"]=terminal-out["cycle"]
    out["RUL"]=out["RUL_raw"].clip(upper=cap)
    return out

def add_test_target(df, rul_path):
    rul=pd.read_csv(rul_path, sep=r"\s+", header=None).iloc[:,0].to_numpy(dtype=float)
    units=np.sort(df["unit"].unique())
    if len(units)!=len(rul):
        raise ValueError(f"Test engines ({len(units)}) != RUL labels ({len(rul)}).")
    final=pd.DataFrame({"unit":units,"final_RUL":rul})
    out=df.merge(final,on="unit",how="left",validate="many_to_one")
    last=out.groupby("unit")["cycle"].transform("max")
    out["RUL"]=last-out["cycle"]+out["final_RUL"]
    return out

def add_features(df, sensors, window):
    out=df.sort_values(["unit","cycle"]).copy()
    feats=[]
    for c in sensors:
        # trailing window uses only current and prior cycles for that engine
        mean_name=f"{c}_rollmean{window}"
        std_name=f"{c}_rollstd{window}"
        out[mean_name]=out.groupby("unit")[c].transform(
            lambda s:s.rolling(window,min_periods=1).mean())
        out[std_name]=out.groupby("unit")[c].transform(
            lambda s:s.rolling(window,min_periods=2).std()).fillna(0.0)
        feats.extend([c,mean_name,std_name])
    feats += ["op1","op2","op3","cycle"]
    return out,feats

def nasa_score(y_true,y_pred):
    # PHM08/C-MAPSS asymmetric score: positive error means late prediction
    # (predicted RUL > true RUL); negative means early prediction.
    d=np.asarray(y_pred)-np.asarray(y_true)
    terms=np.where(d<0, np.exp(-d/13.0)-1.0, np.exp(d/10.0)-1.0)
    return float(np.sum(terms))

def metrics(y,p):
    return {
        "MAE":float(mean_absolute_error(y,p)),
        "RMSE":float(np.sqrt(mean_squared_error(y,p))),
        "R2":float(r2_score(y,p)),
        "NASA_asymmetric_score":nasa_score(y,p)
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--data_dir",required=True)
    ap.add_argument("--output_dir",default="results_fd001")
    ap.add_argument("--seed",type=int,default=42)
    ap.add_argument("--rul_cap",type=float,default=125.0)
    ap.add_argument("--window",type=int,default=5)
    ap.add_argument("--validation_fraction",type=float,default=.2)
    args=ap.parse_args()
    data=Path(args.data_dir); out=Path(args.output_dir); out.mkdir(parents=True,exist_ok=True)
    paths=[data/"train_FD001.txt",data/"test_FD001.txt",data/"RUL_FD001.txt"]
    for p in paths:
        if not p.exists(): raise FileNotFoundError(p)
    train=read_cmapss(paths[0]); test=read_cmapss(paths[1])
    train=add_train_target(train,args.rul_cap)
    test=add_test_target(test,paths[2])

    # Remove constant channels based on the training portion only.
    variable=[c for c in SENSORS if train[c].nunique(dropna=False)>1]
    train,features=add_features(train,variable,args.window)
    test,_=add_features(test,variable,args.window)

    # Group split before fitting any model; each engine belongs to one partition.
    split=GroupShuffleSplit(n_splits=1,test_size=args.validation_fraction,random_state=args.seed)
    i_tr,i_va=next(split.split(train[features],train["RUL"],groups=train["unit"]))
    tr=train.iloc[i_tr]; va=train.iloc[i_va]
    if set(tr.unit).intersection(set(va.unit)):
        raise RuntimeError("Engine leakage detected in validation split.")

    models={
      "random_forest":RandomForestRegressor(n_estimators=400,min_samples_leaf=2,
          max_features=0.8,n_jobs=-1,random_state=args.seed),
      "extra_trees":ExtraTreesRegressor(n_estimators=400,min_samples_leaf=2,
          max_features=0.8,n_jobs=-1,random_state=args.seed),
      "hist_gradient_boosting":HistGradientBoostingRegressor(max_iter=250,
          learning_rate=.05,l2_regularization=1.0,random_state=args.seed)
    }
    results={"dataset":"NASA C-MAPSS FD001","seed":args.seed,
      "rul_cap_training_only":args.rul_cap,"rolling_window_cycles":args.window,
      "train_engines":int(train.unit.nunique()),
      "validation_engines":int(va.unit.nunique()),
      "test_engines":int(test.unit.nunique()),
      "train_rows":int(len(train)),"test_rows":int(len(test)),
      "features":features,"source_file_sha256":{p.name:sha256(p) for p in paths},
      "models":{}}
    fitted={}
    for name,model in models.items():
        pipe=make_pipeline(SimpleImputer(strategy="median"),model)
        pipe.fit(tr[features],tr["RUL"])
        val_pred=pipe.predict(va[features])
        # Report validation error against both the capped training target and
        # the uncapped physical RUL, so the target transformation is explicit.
        results["models"][name]={
            "validation_capped_target":metrics(va["RUL"].to_numpy(),val_pred),
            "validation_uncapped_target":metrics(va["RUL_raw"].to_numpy(),val_pred)
        }
        fitted[name]=pipe

    # Retrain on all training engines after validation model selection.
    # These fixed configurations are not tuned on official test outcomes.
    last=test.sort_values(["unit","cycle"]).groupby("unit",as_index=False).tail(1).sort_values("unit")
    y_test=last["RUL"].to_numpy(dtype=float)
    prediction_rows=[]
    cycle_predictions={}
    for name,model in models.items():
        pipe=make_pipeline(SimpleImputer(strategy="median"),model)
        pipe.fit(train[features],train["RUL"])
        pred=pipe.predict(last[features])
        results["models"][name]["official_test"]=metrics(y_test,pred)
        # Keep predictions for every observed test cycle for a replayable,
        # model-generated virtual state (never copy the ground-truth RUL into it).
        cycle_predictions[name]=pipe.predict(test[features])
        for unit,cycle,truth,estimate in zip(last.unit,last.cycle,y_test,pred):
            prediction_rows.append({"model":name,"unit":int(unit),"last_observed_cycle":int(cycle),
                                    "true_terminal_RUL_for_evaluation_only":float(truth),
                                    "predicted_terminal_RUL":float(estimate),
                                    "error_pred_minus_true":float(estimate-truth)})
        # Save fitted model for reproducibility
        import joblib
        joblib.dump(pipe,out/f"{name}.joblib")

    pd.DataFrame(prediction_rows).to_csv(out/"test_predictions.csv",index=False)
    # Select the model using validation MAE only; official test scores do not
    # influence selection. Then export model-generated per-cycle state estimates.
    selected=min(results["models"],key=lambda n:
        results["models"][n]["validation_capped_target"]["MAE"])
    replay=test[["unit","cycle"]+variable].copy()
    replay["predicted_RUL"]=cycle_predictions[selected]
    replay["selected_model_validation_MAE"]=results["models"][selected]["validation_capped_target"]["MAE"]
    replay["model_version"]=selected
    replay["state_record_type"]="observed_sensor_snapshot_plus_model_estimate"
    replay.to_csv(out/"twin_replay_sensor_state.csv",index=False)
    # Ground truth is kept in a separate evaluation-only file, not in the
    # operational twin-state replay artifact.
    test[["unit","cycle","RUL"]].to_csv(out/"test_ground_truth_evaluation_only.csv",index=False)
    results["selected_model_by_validation_MAE"]=selected
    (out/"metrics.json").write_text(json.dumps(results,indent=2))
    summary=[]
    for m,v in results["models"].items():
        summary.append({"model":m,
                        **{f"validation_capped_{k}":x for k,x in v["validation_capped_target"].items()},
                        **{f"validation_uncapped_{k}":x for k,x in v["validation_uncapped_target"].items()},
                        **{f"test_{k}":x for k,x in v["official_test"].items()}})
    pd.DataFrame(summary).to_csv(out/"model_comparison.csv",index=False)
    print(json.dumps({"status":"completed","output_dir":str(out),
                      "test_metrics":{m:v["official_test"] for m,v in results["models"].items()}},indent=2))

if __name__=="__main__":
    main()

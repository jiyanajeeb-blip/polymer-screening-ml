import numpy as np
import pandas as pd
from sklearn.feature_selection import mutual_info_regression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ORIGINAL_8 = ['FCSP3', 'GATS1d', 'BalabanJ', 'nAromAtom', 'SaasC', 'Xch-6d', 'RotRatio', 'nHRing']

def rank_features(X, y, kmax=50, corr=0.95, seed=42):
    med = X.median()
    Xf = X.fillna(med)
    sd = Xf.std()
    cand = sd[sd > 0].index
    mi = pd.Series(mutual_info_regression(Xf[cand].values, np.asarray(y), random_state=seed), index=cand)
    Z = (Xf[cand] - Xf[cand].mean()) / Xf[cand].std()
    chosen = []
    for c in mi.sort_values(ascending=False, kind='stable').index:
        if len(chosen) >= kmax:
            break
        if chosen:
            r = np.abs(Z[chosen].values.T @ Z[c].values) / (len(Z) - 1)
            if r.max() > corr:
                continue
        chosen.append(c)
    return chosen, med

def prepare(X, features, med):
    return X[features].fillna(med[features])

def scores(y_true, y_pred):
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    return {'MAE': mean_absolute_error(y_true, y_pred),
            'RMSE': float(np.sqrt(mean_squared_error(y_true, y_pred))),
            'R2': r2_score(y_true, y_pred)}

def make_model(name, seed=42, params=None):
    from sklearn.dummy import DummyRegressor
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import RidgeCV
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.gaussian_process import GaussianProcessRegressor
    from sklearn.gaussian_process.kernels import RBF, WhiteKernel, ConstantKernel
    if name == 'Mean baseline':
        return DummyRegressor(strategy='mean')
    if name == 'Ridge':
        return make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-3, 3, 13)))
    if name == 'Random forest':
        return RandomForestRegressor(n_estimators=300, min_samples_leaf=2, n_jobs=-1, random_state=seed)
    if name == 'CatBoost':
        from catboost import CatBoostRegressor
        p = dict(iterations=1000, learning_rate=0.05, depth=6)
        p.update(params or {})
        return CatBoostRegressor(**p, random_seed=seed, verbose=0, allow_writing_files=False, thread_count=-1)
    if name == 'Gaussian process':
        kernel = ConstantKernel(1.0) * RBF(length_scale=1.0) + WhiteKernel(noise_level=0.1)
        return make_pipeline(StandardScaler(), GaussianProcessRegressor(kernel=kernel, normalize_y=True, random_state=seed))
    if name == 'Original study (CatBoost defaults)':
        from catboost import CatBoostRegressor
        return CatBoostRegressor(random_seed=seed, verbose=0, allow_writing_files=False, thread_count=-1)
    raise ValueError(name)

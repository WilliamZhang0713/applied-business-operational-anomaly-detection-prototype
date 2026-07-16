import numpy as np
import pandas as pd

def generate_data(n=5000,seed=42):
 r=np.random.default_rng(seed)
 amount=r.lognormal(4,0.6,n)
 frequency=r.poisson(10,n)
 delay=r.gamma(2,2,n)
 volatility=r.random(n)
 anomaly=r.choice([0,1],n,p=[0.96,0.04])
 amount+=anomaly*r.lognormal(5,0.8,n)
 delay+=anomaly*r.gamma(5,5,n)
 return pd.DataFrame({'amount':amount,'frequency':frequency,'delay':delay,'volatility':volatility,'label':anomaly})

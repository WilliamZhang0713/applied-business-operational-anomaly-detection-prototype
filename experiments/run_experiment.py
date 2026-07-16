from src.data_generator import generate_data
from src.preprocessing import features
from src.baseline import ZScoreDetector
from src.model import build_model
from src.evaluation import evaluate
import json
from pathlib import Path

df=generate_data(); X=features(df); y=df.label
b=ZScoreDetector().fit(X); bp=b.predict(X)
m=build_model(); mp=(m.fit_predict(X)==-1).astype(int)
Path('outputs').mkdir(exist_ok=True)
json.dump({'baseline':evaluate(y,bp),'model':evaluate(y,mp)},open('outputs/metrics.json','w'),indent=2)
print('completed')

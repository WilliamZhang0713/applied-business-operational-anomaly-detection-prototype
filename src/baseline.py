import numpy as np
class ZScoreDetector:
 def fit(self,X):
  self.mean=X.mean(); self.std=X.std(); return self
 def predict(self,X):
  score=((X-self.mean)/self.std).abs().max(axis=1)
  return (score>3).astype(int)

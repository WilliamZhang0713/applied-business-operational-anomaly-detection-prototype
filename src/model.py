from sklearn.ensemble import IsolationForest

def build_model():
 return IsolationForest(contamination=0.04,random_state=42)

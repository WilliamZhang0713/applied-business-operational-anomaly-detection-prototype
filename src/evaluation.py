from sklearn.metrics import precision_score,recall_score,f1_score

def evaluate(y,p):
 return {'precision':float(precision_score(y,p)),'recall':float(recall_score(y,p)),'f1':float(f1_score(y,p))}

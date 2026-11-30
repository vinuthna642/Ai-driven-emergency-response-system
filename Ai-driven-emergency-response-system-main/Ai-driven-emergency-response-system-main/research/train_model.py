import pandas as pd, joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from config.settings import DATASET_PATH, MODEL_PATH
from research.generators.dataset_generator import generate_dataset
from ai.emergency_classifier import FEATURES

def train():
    if not DATASET_PATH.exists(): generate_dataset(100)
    df=pd.read_csv(DATASET_PATH)
    X=df[FEATURES].astype(float); y=df["emergency_type"]
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
    model=RandomForestClassifier(n_estimators=80,random_state=42,n_jobs=-1)
    model.fit(Xtr,ytr)
    pred=model.predict(Xte)
    print("Accuracy:",round(accuracy_score(yte,pred),4))
    print(classification_report(yte,pred,zero_division=0))
    joblib.dump(model,MODEL_PATH)
    print("Saved:",MODEL_PATH)

if __name__=="__main__": train()

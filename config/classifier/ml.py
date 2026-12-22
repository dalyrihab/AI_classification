from pathlib import Path 
import joblib
import cv2
import numpy as np 
import pandas as pd
MODEL_PATH =Path(__file__).parent/"artifacts"/"modele_fruits.pkl"
model=joblib.load(MODEL_PATH)
NOMS={0:"Pomme",1:"Banane"}
def extract_features(contenu):
    img = cv2.imdecode(np.frombuffer(contenu,np.int8), cv2.IMREAD_COLOR)

    if img is None:
        return None

    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (100, 100))

    R, G, B = cv2.split(img)

    features = [
        np.mean(R), np.mean(G), np.mean(B),
        np.std(R), np.std(G), np.std(B)
    ]

    return features

def predict_fruit(contenu):
    features=extract_features(contenu)
    colonnes=[ "mean_R", "mean_G","mean_B",
            "std_R", "std_G", "std_B"]
    x_new=pd.DataFrame([features],columns=colonnes)
    classe=int(model.predict(x_new)[0])
    return{
        "classe":classe,
        "fruit":NOMS[classe]
    }

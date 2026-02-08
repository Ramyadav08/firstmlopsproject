import pandas as pd    
import numpy as np
import os
import joblib
from pathlib import Path

class Prediction_pipeline:
    def __init__(self):
        self.model=joblib.load(Path("artifacts/model_trainer/model.joblib"))
    
    def predict(self,data):
        prediction=self.model.predict(data)
        return prediction
    
    
        
        
  
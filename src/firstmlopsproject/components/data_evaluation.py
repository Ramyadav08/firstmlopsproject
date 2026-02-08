import pandas as pd    
import numpy as np
from sklearn.linear_model import ElasticNet
from src.firstmlopsproject import logger
import os
import joblib
import json
from pathlib import Path
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from urllib.parse import urlparse
import mlflow
import mlflow.sklearn
from src.firstmlopsproject.entities.config_entity import (DataModelEvaluationConfig)
import os     
os.environ["MLFLOW_TRACKING_URI"] = "https://dagshub.com/ramrekhayadav64/firstmlopsproject.mlflow"
os.environ["MLFLOW_TRACKING_USERNAME"] = "ramrekhayadav64"
os.environ["MLFLOW_TRACKING_PASSWORD"] = "a1965f5b470c2ad9814d2fa127bc7491be9e42d3"

from src.firstmlopsproject.constants import *
from src.firstmlopsproject.utils.common import create_directories,read_yaml,save_json

class ModelEvaluation:
    def __init__(self,config:DataModelEvaluationConfig):
        self.config=config
    
    def evaluate_metrics(self,actual, pred):
        rmse= np.sqrt(mean_squared_error(actual, pred))
        mae= mean_absolute_error(actual, pred)
        r2_square= r2_score(actual, pred)
        return rmse, mae, r2_square
    
    def log_into_mlflow(self):
        test_data=pd.read_csv(self.config.test_data_path)
        model=joblib.load(self.config.model_path)
        test_x=test_data.drop(self.config.target_col, axis=1)
        test_y=test_data[self.config.target_col]
        
        mlflow.set_registry_uri(self.config.mlflow_uri)
        tracking_url_type_store = urlparse(self.config.mlflow_uri).scheme
        
        with mlflow.start_run():
            predicted_qualities=model.predict(test_x)
            
            (rmse, mae, r2_square)=self.evaluate_metrics(test_y, predicted_qualities)
            
            #save metrics as local
            scores={"rmse": rmse, "mae": mae, "r2_square": r2_square}
            
            save_json(path=Path(self.config.metric_file_name), data=scores)
            
            
            mlflow.log_params(self.config.all_params)
            
            mlflow.log_metric("rmse", rmse)
            mlflow.log_metric("mae", mae)
            mlflow.log_metric("r2_square", r2_square)
            
            if tracking_url_type_store!="file":
                mlflow.sklearn.log_model(model, "model", registered_model_name="ElasticNetWineModel")
            else:
                mlflow.sklearn.log_model(model, "model")        
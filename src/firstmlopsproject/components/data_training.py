import os     
import pandas as pd
from sklearn.linear_model import ElasticNet
from src.firstmlopsproject import logger
from src.firstmlopsproject.entities.config_entity import (DataModelTrainConfig)
import joblib



class ModelTrainer:
    def __init__(self,config:DataModelTrainConfig):
        self.config=config
        
    def train_model(self):
        train_data=pd.read_csv(self.config.train_data_path)
        test_data=pd.read_csv(self.config.test_data_path)
        
        train_x=train_data.drop(self.config.target_col,axis=1)
        train_y=train_data[self.config.target_col]
        
        test_x=test_data.drop(self.config.target_col,axis=1)
        test_y=test_data[self.config.target_col]
        
        lr=ElasticNet(alpha=self.config.alpha,l1_ratio=self.config.l1_ratio,random_state=42)
        lr.fit(train_x,train_y)
        
        joblib.dump(lr,os.path.join(self.config.root_dir,self.config.model_name))
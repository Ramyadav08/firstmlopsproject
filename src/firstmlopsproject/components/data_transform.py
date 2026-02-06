import os
from src.firstmlopsproject import logger
from src.firstmlopsproject.entities.config_entity import (DataTransformationConfig)
import pandas as pd
from sklearn.model_selection import train_test_split

class DataTransFormation:
    def __init__(self,config:DataTransformationConfig):
        self.config=config
        
    def train_test_splitting(self):
        data=pd.read_csv(self.config.data_path)
        # split the data into train and test
        train,test=train_test_split(data)
        train.to_csv(os.path.join(self.config.root_dir,"train.csv"),index=False)
        test.to_csv(os.path.join(self.config.root_dir,"test.csv"),index=False)
        logger.info(f"splitting the data into train and test and saved in {self.config.root_dir}")
        logger.info(f"train data shape: {train.shape}")
        logger.info(f"test data shape: {test.shape}")
        print(train.shape)
        print(test.shape)
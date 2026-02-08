from src.firstmlopsproject.config.configuration import ConfigurationManager
from src.firstmlopsproject.components.data_training import ModelTrainer
from src.firstmlopsproject import logger


STAGE_NAME="Model Training Stage"

class DataTrainingPipeline:
    def __init__(self):
        pass
    
    def initiate_data_training(self):
        config=ConfigurationManager()
        data_model_train_config=config.get_data_ModelTrain_config()
        model_trainer=ModelTrainer(config=data_model_train_config)
        model_trainer.train_model()
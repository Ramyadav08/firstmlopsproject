from src.firstmlopsproject.config.configuration import ConfigurationManager
from src.firstmlopsproject.components.data_evaluation import ModelEvaluation
from src.firstmlopsproject import logger

STAGE_NAME="Data Evaluation Stage"

class DataEvaluationPipeline:
    def __init__(self):
        pass
    def initiate_data_evaluation(self):
        config=ConfigurationManager()
        model_evaluation_config=config.get_model_evaluation_config()
        model_evaluation=ModelEvaluation(config=model_evaluation_config)
        model_evaluation.log_into_mlflow()
